from roboflow import Roboflow

rf = Roboflow(api_key="S8UhyaRyIOUV0rDMc0FI")
project = rf.workspace("sema-bntez").project("drowning-detection-t3ymy")
version = project.version(2)
dataset = version.download("yolov7")


