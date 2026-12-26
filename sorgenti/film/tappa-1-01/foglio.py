import sys,glob;from PIL import Image
F=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=4;o=Image.new('RGB',(c*480,-(-len(F)//c)*270))
for i,f in enumerate(F):o.paste(Image.open(f).resize((480,270)),(i%c*480,i//c*270))
o.save(sys.argv[2])
