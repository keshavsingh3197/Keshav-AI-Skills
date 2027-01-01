"""Autopilot for the Bhakti Katha series: as each film's real voice lands (voice_queue.py), finish and schedule it.

    python -I -X utf8 auto.py        # runs until every film in series.json is scheduled or stopped; log: <films>/_auto.log

Per film, in series order, once voice/words.json exists:
  cards (real timing) -> board (re-planned on the real voice; must pass check_plan) -> film (render, sound, master, QA)
  -> remaster once if QA fails -> make_meta.py -> schedule_katha.ps1 -> track.py
A film that still fails is moved out of the schedule's way (its mp4 goes to out/<name>_qafail.mp4), noted in
<films>/_auto_stopped.json and left for a person; the autopilot carries on with the next film.
Storyboards were reviewed by eye on estimated timing first; the real voice only shifts the cut times.
"""
import json
import os
import subprocess
import sys
import time
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import FILMS, SKILL
T = f"{FILMS}/_tools"
PY = [sys.executable, "-I", "-X", "utf8"]
LOG = f"{FILMS}/_auto.log"
STOP = f"{FILMS}/_auto_stopped.json"
ACCENT = {
    "sanjeevani": "हनुमान संजीवनी लक्ष्मण राम सुषेण पर्वत मेघनाद शक्ति",
    "durga_mahishasur": "दुर्गा महिषासुर देवी सिंह त्रिशूल देवता",
    "sudama": "सुदामा कृष्ण द्वारका चावल मित्र",
    "dhruv": "ध्रुव नारायण नारद तपस्या माता",
    "shabari": "शबरी राम बेर लक्ष्मण मतंग",
    "kevat": "केवट राम गंगा चरण सीता लक्ष्मण",
    "gita_kurukshetra": "अर्जुन कृष्ण गीता कुरुक्षेत्र धर्म कर्म",
    "vaman_bali": "वामन बलि विष्णु अदिति शुक्राचार्य पग",
    "kaliya_daman": "कन्हैया कालिय यमुना नाग कृष्ण फन",
    "ajamil": "अजामिल नारायण यमदूत विष्णु नाम पाप",
    "ganga_avataran": "गंगा भगीरथ महादेव शिव सगर जटाओं",
    "ram_setu": "राम सेतु सागर नल नील वानर शिव",
    "hanuman_ram_milan": "हनुमान राम लक्ष्मण सुग्रीव प्रभु सेवक",
    "bharat_paduka": "भरत राम खड़ाऊँ अयोध्या चित्रकूट नंदीग्राम",
    "shiv_parvati": "पार्वती शिव शंभु अपर्णा सप्तऋषि महादेव",
    "ganesh_parikrama": "गणेश कार्तिकेय शिव पार्वती परिक्रमा माता पिता",
    "damodar_leela": "कन्हैया यशोदा दामोदर रस्सी ऊखल माँ",
    "krishna_janm": "कृष्ण कंस देवकी वसुदेव योगमाया यमुना प्रभु",
    "bal_hanuman": "हनुमान सूर्य इंद्र पवन ब्रह्मा वज्र बालक",
    "ahalya_uddhar": "अहल्या प्रभु शिला राम चरणों गौतम रघुवीर",
    "dhanush_bhang": "धनुष राम सीता जनक शिव जयमाला प्रभु",
    "nachiketa": "नचिकेता यमराज आत्मा पिता वर मृत्यु ज्ञान",
    "jatayu": "जटायु रावण प्रभु सीता राम गिद्धराज नाम",
    "ashok_vatika": "हनुमान माता सीता मुद्रिका रावण राम प्रभु",
    "draupadi_akshay_patra": "द्रौपदी कृष्ण पात्र दुर्वासा कण प्रभु वासुदेव",
    "vibhishan_sharan": "विभीषण राम शरण रावण लंकेश प्रभु हनुमान",
    "savitri_satyavan": "सावित्री सत्यवान यमराज नारद प्राण धर्म वर",
    "ganesh_lekhan": "गणेश व्यास महाभारत लेखनी श्लोक अंजन गीता",
    "ram_rajyabhishek": "राम अयोध्या भरत पादुका सीता हनुमान राज्याभिषेक",
    "ambarish": "अम्बरीष दुर्वासा चक्र सुदर्शन एकादशी प्रभु भक्त",
    "garud_amrit": "गरुड़ विनता अमृत नाग विष्णु कलश माँ",
    "shravan_kumar": "श्रवण दशरथ माता पिता जल बाण सरयू",
    "nandi": "नन्दी शिलाद महादेव शिव पार्वती गणों भक्ति",
    "karn_kavach": "कर्ण कवच कुंडल सूर्य इंद्र दान शक्ति",
    "valmiki_shloka": "वाल्मीकि नारद क्रौंच श्लोक ब्रह्मा राम रामायण",
    "harishchandra": "हरिश्चंद्र सत्य विश्वामित्र रानी रोहिताश्व काशी श्मशान",
    "lav_kush": "लव कुश राम वाल्मीकि रामायण सीता वीणा",
    "ram_vanvas": "राम कैकेयी दशरथ सीता लक्ष्मण वचन वन",
    "vrikasur": "महादेव वृकासुर भस्मासुर विष्णु वर भोलेनाथ भस्म",
    "akrur_darshan": "अक्रूर कृष्ण बलराम यमुना विष्णु शेषनाग प्रभु",
    "hanuman_samudra_langhan": "हनुमान सागर सुरसा मैनाक लंका राम जामवंत",
    "rantidev": "रन्तिदेव अतिथि भोजन जल प्रभु दान भक्ति",
    "ravan_kailash": "रावण कैलाश महादेव नन्दी पार्वती अँगूठा स्तुति",
    "vidur_bhoj": "कृष्ण विदुर दुर्योधन श्रद्धा प्रेम भोजन भाव",
    "lanka_dahan": "हनुमान लंका रावण पूँछ आग सीता विभीषण",
    "uddhav_gopi": "उद्धव गोपियाँ कृष्ण ब्रज प्रेम ज्ञान यशोदा",
    "angad_paon": "अंगद रावण राम पैर सभा मेघनाद चरण",
    "ram_janm": "राम दशरथ कौशल्या यज्ञ खीर अयोध्या कृपाला",
    "putana_moksha": "पूतना कृष्ण कंस गोकुल यशोदा विष माता",
    "rukmini_vivah": "रुक्मिणी कृष्ण शिशुपाल रुक्मी अंबिका द्वारका संदेश",
    "brahma_moh": "ब्रह्मा कन्हैया बछड़े ग्वाल माया विष्णु ब्रज",
    "kirat_arjun": "किरात अर्जुन महादेव गांडीव सूअर माला पाशुपत",
    "kamdev_dahan": "कामदेव महादेव समाधि तीसरा भस्म रति अनंग",
    "ganesh_janm": "गणेश पार्वती महादेव द्वार त्रिशूल हाथी गणपति",
    "narad_moh": "नारद नारायण माया स्वयंवर वानर शाप अभिमान",
    "dadhichi": "दधीचि वृत्रासुर वज्र इंद्र हड्डियाँ दान देवता",
    "prithu": "पृथु धरती पृथ्वी गाय अन्न बछड़ा प्रजा",
}

# a newer film may keep its accent words in <films>/<slug>/accent.txt (one line) instead of the table above
for _slug in os.listdir(FILMS):
    _ap = os.path.join(FILMS, _slug, "accent.txt")
    if _slug not in ACCENT and os.path.isfile(_ap):
        ACCENT[_slug] = open(_ap, encoding="utf-8").read().strip()


SKILL_CHECK_GRANTH = f"{SKILL}/scripts/check_granth.py"


def log(msg):
    line = f"{datetime.now():%H:%M:%S} {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd, timeout=3600):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
    out = (p.stdout or "") + (p.stderr or "")
    return p.returncode, out


def result(out):
    lines = [l for l in out.splitlines() if l.startswith("RESULT")]
    return lines[-1] if lines else "RESULT: none"


def stopped():
    return json.load(open(STOP, encoding="utf-8")) if os.path.exists(STOP) else {}


def stop(slug, why):
    s = stopped()
    s[slug] = why
    json.dump(s, open(STOP, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"STOPPED {slug}: {why}")


def finish(slug):
    d = f"{FILMS}/{slug}"
    log(f"=== {slug}: voice is in; finishing")
    _, out = run(PY + [f"{T}/katha.py", "cards", slug, ACCENT.get(slug, "")])
    if "RESULT: OK" not in out:
        return stop(slug, "cards: " + result(out))
    _, out = run(PY + [f"{T}/katha.py", "board", slug])
    log(f"  {result(out)}")
    if "RESULT: OK board" not in out:
        fails = [l.strip() for l in out.splitlines() if "FAIL" in l and "RESULT" not in l]
        return stop(slug, "board check on real voice: " + "; ".join(fails[:3]))
    # never publish a line whose granth place is still marked *(verify)*: hold the film until it is re-read
    _, out = run(PY + [SKILL_CHECK_GRANTH, d, "--publish"])
    if "GRANTH OK" not in out:
        fails = [l.split(": ", 1)[-1] for l in out.splitlines() if l.startswith("FAIL")]
        return stop(slug, "granth not verified (re-read these, update granth_check.md, then remove this entry): " + "; ".join(fails[:4]))
    _, out = run(PY + [f"{T}/katha.py", "film", slug], timeout=7200)
    log(f"  {result(out)}")
    if "RESULT: OK film" not in out:
        _, out = run(PY + [f"{T}/katha.py", "remaster", slug], timeout=3600)
        log(f"  {result(out)}")
        if "RESULT: OK remaster" not in out:
            fmt = json.load(open(f"{d}/plan.json", encoding="utf-8"))["format"]
            mp4 = f"{d}/{slug}_{fmt}.mp4"
            if os.path.exists(mp4):
                os.replace(mp4, f"{d}/out/{slug}_{fmt}_qafail.mp4")
            return stop(slug, "QA after remaster: " + result(out))
    _, out = run(PY + [f"{T}/make_meta.py"])
    log("  meta written")
    code, out = run(["powershell", "-ExecutionPolicy", "Bypass", "-File", f"{FILMS}/schedule_katha.ps1"], timeout=3600)
    for l in out.splitlines():
        if l.startswith((">>>", "SKIP", "STOPPED", "Could not")) or '"publishAtIst"' in l or '"videoId"' in l:
            log("  " + l.strip())
    if code != 0:
        log("  schedule did not finish (see above); the film is ready and will be scheduled on the next run")
    run(PY + [f"{T}/track.py", "--channel"], timeout=600)


def main():
    log("autopilot started")
    retry_schedule = 0
    while True:
        # re-read each pass so films added to the series later are picked up without a restart
        series = json.load(open(f"{FILMS}/series.json", encoding="utf-8"))["films"]
        st = stopped()
        pending = []
        for j in series:
            s, d = j["slug"], f"{FILMS}/{j['slug']}"
            if s in st or any(f.startswith(s + "_") and f.endswith(".mp4") for f in os.listdir(d)):
                continue
            pending.append(s)
            if os.path.exists(f"{d}/voice/words.json"):
                finish(s)
                break
        else:
            if not pending:
                # everything is rendered or stopped: one last schedule pass for anything a quota cut short
                run(["powershell", "-ExecutionPolicy", "Bypass", "-File", f"{FILMS}/schedule_katha.ps1"], timeout=3600)
                run(PY + [f"{T}/track.py", "--channel"], timeout=600)
                log("autopilot done: every film is rendered or stopped; see TRACKER.md")
                return
            q = open(f"{FILMS}/_voice_queue.log", encoding="utf-8", errors="replace").read()
            if "QUEUE EMPTY" in q or "\nFAILED " in q:
                log("voice queue has ended but films still lack a voice: " + ", ".join(pending))
                return
            time.sleep(60)
            retry_schedule += 1
            if retry_schedule % 60 == 0:  # hourly: schedule anything a YouTube quota stop left behind
                run(["powershell", "-ExecutionPolicy", "Bypass", "-File", f"{FILMS}/schedule_katha.ps1"], timeout=3600)


if __name__ == "__main__":
    main()
