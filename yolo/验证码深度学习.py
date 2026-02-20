import ultralytics
a=ultralytics.YOLO('best.pt')
x=a.predict("/home/Past/Desktop/studio.ixigua.com_welcome.png",save=True)
for r in x:
    xywh=r.boxes.xywh.tolist()
    print(xywh[0])

