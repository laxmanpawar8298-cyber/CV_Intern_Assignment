"""
NVIDIA DeepStream Vehicle Detection Pipeline.

Video Source
    -> nvstreammux
    -> nvinfer
    -> nvtracker
    -> nvvideoconvert
    -> nvdsosd
    -> Video Sink
"""

from pathlib import Path

from src.analytics import VehicleAnalytics


class DeepStreamPipeline:
    """Build and execute the NVIDIA DeepStream pipeline."""

    VEHICLE_CLASSES = {
        2: "Car",
        3: "Motorcycle",
        5: "Bus",
        7: "Truck"
    }

    def __init__(
        self,
        video_source,
        infer_config,
        tracker_config,
        tracker_lib
    ):
        self.video_source = Path(video_source)
        self.infer_config = Path(infer_config)
        self.tracker_config = Path(tracker_config)
        self.tracker_lib = Path(tracker_lib)

        self.pipeline = None
        self.Gst = None
        self.analytics = VehicleAnalytics()

    def create_element(self, factory, name):
        """Create a GStreamer element."""

        element = self.Gst.ElementFactory.make(factory, name)

        if element is None:
            raise RuntimeError(
                f"Unable to create GStreamer element: {factory}"
            )

        return element

    def link_elements(self, elements):
        """Link GStreamer elements in sequence."""

        for first, second in zip(elements, elements[1:]):
            if not first.link(second):
                raise RuntimeError(
                    f"Unable to link {first.get_name()} "
                    f"to {second.get_name()}"
                )

    def on_decode_pad_added(self, decoder, pad, stream_muxer):
        """Connect decoded video to the stream muxer."""

        caps = pad.get_current_caps()

        if caps is None:
            return

        features = caps.get_features(0)

        if not features.contains("memory:NVMM"):
            print("Decoded stream is not using NVMM memory.")
            return

        sink_pad = stream_muxer.get_static_pad("sink_0")

        if not sink_pad.is_linked():
            result = pad.link(sink_pad)

            if result == self.Gst.PadLinkReturn.OK:
                print("Video source connected to stream muxer.")
            else:
                print("Unable to connect video source.")

    def on_buffer_probe(self, pad, info, user_data):
        """Read DeepStream vehicle metadata."""

        import pyds

        gst_buffer = info.get_buffer()

        if gst_buffer is None:
            return self.Gst.PadProbeReturn.OK

        batch_meta = pyds.gst_buffer_get_nvds_batch_meta(
            hash(gst_buffer)
        )

        frame_list = batch_meta.frame_meta_list

        while frame_list is not None:
            try:
                frame_meta = pyds.NvDsFrameMeta.cast(
                    frame_list.data
                )

                object_list = frame_meta.obj_meta_list

                detections = []

                while object_list is not None:
                    try:
                        obj_meta = pyds.NvDsObjectMeta.cast(
                            object_list.data
                        )

                        class_name = self.VEHICLE_CLASSES.get(
                            obj_meta.class_id
                        )

                        track_id = int(obj_meta.object_id)

                        if class_name and track_id != 18446744073709551615:
                            detections.append({
                                "class_name": class_name,
                                "track_id": track_id
                            })

                        object_list = object_list.next

                    except StopIteration:
                        break

                self.analytics.update_counts(detections)
                self.analytics.save_statistics()

                frame_list = frame_list.next

            except StopIteration:
                break

        return self.Gst.PadProbeReturn.OK

    def initialize(self):
        """Initialize DeepStream components."""

        required_files = [
            self.video_source,
            self.infer_config,
            self.tracker_config,
            self.tracker_lib
        ]

        for file_path in required_files:
            if not file_path.exists():
                raise FileNotFoundError(
                    f"Required file not found: {file_path}"
                )

        import gi

        gi.require_version("Gst", "1.0")

        from gi.repository import Gst

        Gst.init(None)
        self.Gst = Gst

        self.pipeline = Gst.Pipeline.new(
            "vehicle-analytics-pipeline"
        )

        source = self.create_element(
            "uridecodebin", "video-source"
        )

        stream_muxer = self.create_element(
            "nvstreammux", "stream-muxer"
        )

        inference = self.create_element(
            "nvinfer", "vehicle-inference"
        )

        tracker = self.create_element(
            "nvtracker", "vehicle-tracker"
        )

        converter = self.create_element(
            "nvvideoconvert", "video-converter"
        )

        osd = self.create_element(
            "nvdsosd", "on-screen-display"
        )

        sink = self.create_element(
            "nveglglessink", "video-output"
        )

        source.set_property(
            "uri", self.video_source.resolve().as_uri()
        )

        stream_muxer.set_property("batch-size", 1)
        stream_muxer.set_property("width", 1280)
        stream_muxer.set_property("height", 720)
        stream_muxer.set_property("live-source", 0)

        inference.set_property(
            "config-file-path", str(self.infer_config)
        )

        tracker.set_property(
            "ll-lib-file", str(self.tracker_lib)
        )

        tracker.set_property(
            "ll-config-file", str(self.tracker_config)
        )

        tracker.set_property("tracker-width", 640)
        tracker.set_property("tracker-height", 384)
        tracker.set_property("enable-batch-process", 1)

        for element in [
            source,
            stream_muxer,
            inference,
            tracker,
            converter,
            osd,
            sink
        ]:
            self.pipeline.add(element)

        self.link_elements([
            stream_muxer,
            inference,
            tracker,
            converter,
            osd,
            sink
        ])

        source.connect(
            "pad-added",
            self.on_decode_pad_added,
            stream_muxer
        )

        osd_sink_pad = osd.get_static_pad("sink")

        osd_sink_pad.add_probe(
            self.Gst.PadProbeType.BUFFER,
            self.on_buffer_probe,
            None
        )

        print("DeepStream pipeline initialized.")

    def run(self):
        """Start and monitor the pipeline."""

        if self.pipeline is None:
            self.initialize()

        bus = self.pipeline.get_bus()

        result = self.pipeline.set_state(
            self.Gst.State.PLAYING
        )

        if result == self.Gst.StateChangeReturn.FAILURE:
            raise RuntimeError(
                "Unable to start DeepStream pipeline."
            )

        print("DeepStream vehicle detection started.")

        try:
            while True:
                message = bus.timed_pop_filtered(
                    self.Gst.CLOCK_TIME_NONE,
                    self.Gst.MessageType.ERROR
                    | self.Gst.MessageType.EOS
                )

                if message.type == self.Gst.MessageType.ERROR:
                    error, debug = message.parse_error()
                    print("Pipeline error:", error)
                    print("Debug:", debug)
                    break

                if message.type == self.Gst.MessageType.EOS:
                    print("Video processing completed.")
                    break

        except KeyboardInterrupt:
            print("Pipeline interrupted.")

        finally:
            self.pipeline.set_state(
                self.Gst.State.NULL
            )
            print("DeepStream pipeline stopped.")