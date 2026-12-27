# leggi.py immagine x0 y0 x1 y1 uscita : punti del volto (478) in pixel dell'immagine intera
import sys,numpy as np,mediapipe as mp,json
from mediapipe.tasks import python as P;from mediapipe.tasks.python import vision as V
from PIL import Image,ImageDraw
f,x0,y0,x1,y1,o=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
I=Image.open(f).convert('RGB');C=I.crop((x0,y0,x1,y1));k=1024/max(C.size);C=C.resize((int(C.width*k),int(C.height*k)),3)
d=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='face_landmarker.task'),num_faces=1,min_face_detection_confidence=.15,min_face_presence_confidence=.1,output_facial_transformation_matrixes=True))
r=d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(np.array(C))))
if not r.face_landmarks:print('nessun volto');sys.exit(1)
L=np.array([[p.x*C.width,p.y*C.height,p.z*C.width] for p in r.face_landmarks[0]])/k+[x0,y0,0];M=np.array(r.facial_transformation_matrixes[0]);np.savez(o,L=L,M=M);print(o,L.min(0),L.max(0));print(M.round(2))
D=ImageDraw.Draw(C);[D.ellipse([(a-x0)*k-2,(b-y0)*k-2,(a-x0)*k+2,(b-y0)*k+2],fill=(0,255,0)) for a,b,_ in L];C.save(o+'.jpg')
