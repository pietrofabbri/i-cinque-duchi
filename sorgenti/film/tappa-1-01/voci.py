import torch,soundfile as sf,sys,time
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16 if len(sys.argv)>9 else torch.float32)
P={
'paggio':("Ecco, adesso sai muoverti. Andiamo da Maurelio.\n\nÈ lì. Ma la Macchia gli ha portato via quasi tutto.\n\nEccola! Si è mangiata la parola!\n\nÈ proprio quello che ci manca.",
 "Voce italiana di un ragazzo di quattordici anni, chiara e svelta, sveglia e un po' ironica. Italiano nativo senza accento straniero. Recitazione naturale da film d'animazione, tono complice, mai infantile."),
'maurelio':("Sono Maurelio. Di me si racconta molto, ma si sa poco.\n\nSi dice che fui vescovo della Chiesa nata a Voghenza, poi passata sul Po.\n\nLa mia festa è il sette...\n\nUna traccia, da sola, non parla.\n\nVuoi imparare a farla parlare?",
 "Voce italiana di un uomo anziano, un vecchio vescovo. Timbro grave, caldo e un po' ruvido, ritmo lento, parole ben scandite, gentile e un poco stanco. Italiano nativo. Recitazione naturale da film, non da predica."),
'borso':("Il santo? E dov'è?\n\nSette. Sette che cosa? Sette pani? Sette metri?\n\nSì. Proviamo.",
 "Voce italiana di un uomo di cinquantasette anni, un duca vanitoso e generoso. Baritono pieno, sicuro di sé, leggermente comico quando non capisce qualcosa. Italiano nativo. Recitazione naturale da film d'animazione.")}
for k,(t,i) in P.items():
  for s in (1,2):
    torch.manual_seed(s*11); a=time.time(); w,sr=m.generate_voice_design(text=t,language="Italian",instruct=i,max_new_tokens=700)
    sf.write(f'voci/{k}{s}.wav',w[0],sr); print(k,s,len(w[0])/sr,round(time.time()-a),flush=True)
