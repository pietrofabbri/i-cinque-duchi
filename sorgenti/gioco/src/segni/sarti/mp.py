import cv2,json,sys,numpy as np,mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
L='/tmp/s/lis/'
SEG={'casa':(L+'casa.mp4',.72,1.68),'libro':(L+'l6.mp4',.60,.96),'soldi':(L+'v2-1_3_2_video_13.mp4',.44,1.96),'grazie':(L+'v2-2_1_1_video_10.mp4',.45,1.30)}
B=lambda f:P.BaseOptions(model_asset_path='/tmp/s/mod/'+f+'.task')
hand=V.HandLandmarker.create_from_options(V.HandLandmarkerOptions(base_options=B('hand_landmarker'),num_hands=2,min_hand_detection_confidence=.2,min_hand_presence_confidence=.2))
pose=V.PoseLandmarker.create_from_options(V.PoseLandmarkerOptions(base_options=B('pose_landmarker_heavy')))
face=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=B('face_landmarker'),min_face_detection_confidence=.2,output_face_blendshapes=True))
out={}
for k,(f,a,b) in SEG.items():
    c=cv2.VideoCapture(f);i=0;R=[];tiles=[]
    while 1:
        ok,im=c.read()
        if not ok:break
        t=i/25;i+=1
        if t<a-.001 or t>b+.001:continue
        h,w=im.shape[:2];cv2.imwrite(f'{k}_{len(R):02d}.png',im)
        I=mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(im,cv2.COLOR_BGR2RGB))
        # il viso e' piccolo nel fotogramma: si ingrandisce la parte alta
        p=pose.detect(I);po=[[q.x*w,q.y*h,q.visibility] for q in p.pose_landmarks[0]] if p.pose_landmarks else None
        nx,ny=(po[0][:2] if po else (w/2,h*.25));s=150;x0=int(max(0,nx-s));y0=int(max(0,ny-s));cr=im[y0:y0+2*s,x0:x0+2*s];cr2=cv2.resize(cr,None,fx=2,fy=2)
        g=face.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cr2,cv2.COLOR_BGR2RGB)))
        fa=[[q.x*cr.shape[1]+x0,q.y*cr.shape[0]+y0] for q in g.face_landmarks[0]] if g.face_landmarks else None
        bs={q.category_name:round(q.score,3) for q in g.face_blendshapes[0]} if g.face_blendshapes else {}
        m=hand.detect(I);ha=[[[q.x*w,q.y*h,q.z] for q in H] for H in m.hand_landmarks]
        R.append(dict(pose=po,face=fa,bs=bs,hands=ha))
        d=im.copy()
        for H in ha:
            for q in H:cv2.circle(d,(int(q[0]),int(q[1])),4,(0,0,255),-1)
        for j in (11,12,13,14,15,16):
            if po:cv2.circle(d,(int(po[j][0]),int(po[j][1])),8,(255,0,255),-1)
        tiles.append(cv2.resize(d,(320,180)))
    out[k]=R;print(k,len(R),'mani',[len(r['hands']) for r in R],'viso',sum(r['face'] is not None for r in R))
    while len(tiles)%6:tiles.append(np.zeros_like(tiles[0]))
    cv2.imwrite(f'L_{k}.png',np.vstack([np.hstack(tiles[j:j+6]) for j in range(0,len(tiles),6)]))
json.dump(out,open('punti.json','w'))
