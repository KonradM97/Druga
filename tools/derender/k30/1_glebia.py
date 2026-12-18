import cv2, numpy as np, onnxruntime as ort, mediapipe as mp
from mediapipe.tasks import python as mpp
from mediapipe.tasks.python import vision
S='C:/Users/Konrad/AppData/Local/Temp/claude/s/961068079633/scratchpad/'
im=cv2.imread('C:/Users/Konrad/AppData/Local/Temp/claude/s/961068079633/scratchpad/k30d/kadr.png'); H,W=im.shape[:2]; print(W,H)
rgb=im[:,:,::-1]
# glebia
d=ort.InferenceSession(S+'modele/depth.onnx'); w,h=1680,952
w,h=1148,644
x=cv2.resize(rgb,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
x=((x-[.485,.456,.406])/[.229,.224,.225]).astype(np.float32).transpose(2,0,1)[None]
o=d.run(None,{d.get_inputs()[0].name:x})[0][0]; print(o.shape,o.min(),o.max())
D=cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC); np.save('D.npy',D)
# maska
s=ort.InferenceSession(S+'modele/seg.onnx')
x=cv2.resize(rgb,(1024,1024)).astype(np.float32)/255-.5
m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0]
m=(m-m.min())/(m.max()-m.min()); M=cv2.resize(m,(W,H)); np.save('Mseg.npy',M)
I=mp.Image(image_format=mp.ImageFormat.SRGB,data=rgb.copy())
f=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_buffer=open(S+'modele/face.task','rb').read()))).detect(I)
F=np.array([[p.x*W,p.y*H,p.z*W] for p in f.face_landmarks[0]]); np.save('F.npy',F); print('twarz',F.shape)
hl=vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(base_options=mpp.BaseOptions(model_asset_buffer=open(S+'modele/hand.task','rb').read()),num_hands=2,min_hand_detection_confidence=.2)).detect(I)
print('dlonie',len(hl.hand_landmarks))
dv=cv2.applyColorMap((255*(D-D.min())/(D.max()-D.min())).astype(np.uint8),cv2.COLORMAP_INFERNO)
mv=(im*(.25+.75*M[:,:,None])).astype(np.uint8)
for p in F: cv2.circle(mv,(int(p[0]),int(p[1])),1,(0,255,0),-1)
cv2.imwrite('da.png',np.vstack([dv,mv])[::2,::2])
