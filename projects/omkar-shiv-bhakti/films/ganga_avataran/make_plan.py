import sys
sys.path.insert(0, __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "_tools"))
from kplan import Film, c, cam

f = Film(__file__)
BHAG = lambda x=0.35, acts=None, facing="right", opts=None, **kw: c("bhagirath", "king", x, facing, {"color": "ochre", "held": "none", **(opts or {})}, acts, **kw)
TAPASVI = lambda x=0.4, acts=None, facing="right", **kw: c("bhagirath_t", "sage", x, facing, {"color": "ochre", "beard": "short", "held": "none"}, acts, **kw)
SHIVA = lambda x=0.5, acts=None, pose=None, **kw: c("shiva", "shiva", x, "left", {"pose": pose} if pose else None, acts, **kw)

# --- scene plan (Valmiki Ramayana, Bala Kanda 38-44): heaven above Kailash, Kapila's place in Rasatala, Sagara's
#     palace, the Himalaya of Anshuman's tapas, Ayodhya's gate, Gokarna's shore, Kailash, the Himalayan shrine,
#     the storm of the descent, Bindusar, the Ganga plain, the ghat of the rishis, svarga ---
SWAR = f.place("swar", "स्वर्ग से कैलाश की ओर", sky="swarga", granth="Bala 43",
               set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 4}])
RASA = f.place("rasa", "रसातल, कपिल मुनि का स्थान", sky="cave", granth="Bala 40", set=[{"piece": "cave"}])
RASA_B = f.place("rasa_b", "रसातल, सगर पुत्रों की राख", sky="patal", granth="Bala 43-44", set=[{"piece": "cave"}])
SAGAR = f.place("sagar", "राजा सगर का महल", sky="court", granth="Bala 41", set=[{"piece": "rajmahal_inner", "time": "dusk"}])
HIM = f.place("him", "हिमालय, अंशुमान का तप", sky="chandni", granth="Bala 41-42", set=[{"piece": "kedarnath", "shrine": False, "time": "night"}])
AYO = f.place("ayo", "अयोध्या का राजद्वार", sky="bhor", granth="Bala 42", set=[{"piece": "palace_gate", "time": "sun", "name": "अयोध्या"}])
GOKARN = f.place("gokarn", "गोकर्ण तीर्थ, पंचाग्नि तप", sky="predawn", granth="Bala 42",
                 set=[{"piece": "sea"}, {"piece": "fire", "x": 0.7}, {"piece": "banyan", "x": 0.1}])
KAIL = f.place("kail", "कैलाश", sky="kailash", granth="Bala 42-43", set=[{"piece": "kailash", "y": 0.24}, {"piece": "clouds", "count": 3}])
SHIVTAP = f.place("shivtap", "हिमालय का शिवालय, एक पैर पर तप", sky="kailash", granth="Bala 43",
                  set=[{"piece": "kedarnath", "time": "night"}])
VEG = f.place("veg", "आकाश से गंगा का वेग", sky="storm", granth="Bala 43",
              set=[{"piece": "himalaya"}, {"piece": "clouds", "count": 5, "dark": True}, {"piece": "lightning"}, {"piece": "rain"}])
BINDU = f.place("bindu", "बिंदुसर", sky="dawn", granth="Bala 43", set=[{"piece": "lotus_lake"}, {"piece": "himalaya"}])
MAIDAN = f.place("maidan", "गंगा का मार्ग, रथ के पीछे", sky="naya_din", granth="Bala 43",
                 set=[{"piece": "river"}, {"piece": "reeds", "x": 0.08}, {"piece": "hills"}, {"piece": "birds", "count": 3}])
GHAT = f.place("ghat", "गंगा तट, ऋषि", sky="subah", granth="Bala 43", set=[{"piece": "ganga_ghat", "time": "day"}])
SWARGA = f.place("swarga", "स्वर्ग", sky="swarga", granth="Bala 43-44", set=[{"piece": "swarga"}])
SANJH = f.place("sanjh", "भागीरथी, संध्या", sky="sanjh", granth="Bala 44", set=[{"piece": "ganga_ghat", "time": "dusk"}])

f.thumb("गंगा अवतरण")
f.shot(1, place=SWAR, title={"hindi": "गंगा अवतरण", "x": 0.2}, cast=[SHIVA(0.55, [{"t": 1.0, "do": "raise_arm"}], "darshan", scale=0.95)], camera=cam(0.5, 0.45, 0.04))
f.shot(2, place=RASA,
       cast=[c("kapil", "sage", 0.74, "left", {"color": "ochre"}, [{"t": 1.2, "do": "raise_arm"}]),
             c("sp1", "warrior", 0.2, "right", {"side": "indian"}, [{"t": 1.6, "do": "exit_fade"}]), c("sp2", "warrior", 0.38, "right", {"side": "indian"}, [{"t": 1.8, "do": "exit_fade"}])],
       transition="glide", sfx=[{"t": 1.6, "kind": "thud"}], camera=cam(0.6))
f.shot(3, place=SAGAR, cast=[c("sagar", "king", 0.3, "right", {"color": "indigo"}, [{"t": 0.6, "do": "kneel", "dur": 1}, {"t": 2.4, "do": "raise_arm"}])], transition="glide", camera=cam(0.4))
f.shot(4, place=HIM, cast=[c("anshu", "king", 0.27, "right", {"color": "cream"}, [{"t": 0.4, "do": "pranam"}, {"t": 2.6, "do": "bow"}]),
       c("dilip", "king", 0.74, "left", {"color": "oxblood"}, [{"t": 1.6, "do": "close_eyes", "dur": 1.4}])], transition="glide", camera=cam(0.5))
f.shot(5, place=AYO, cast=[BHAG(0.79, [{"t": 0.3, "do": "turn"}, {"t": 0.8, "do": "walk", "to": 0.27, "dur": 2.6}], "left")], transition="glide", camera=cam(0.45))
f.shot(6, place=GOKARN, cast=[TAPASVI(0.4, [{"t": 0.6, "do": "close_eyes", "dur": 1}, {"t": 2.0, "do": "pranam"}])],
       transition="glide", camera=cam(0.45, 0.5, 0.05, "pan_left"))
f.shot(7, place=GOKARN, sky="dawn", add=[{"piece": "sunrise", "x": 0.82, "y": 0.38}], cast=[TAPASVI(0.35, [{"t": 0.4, "do": "open_eyes"}, {"t": 1.4, "do": "bow"}])],
       transition="dissolve", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(8, place=KAIL, cast=[SHIVA(0.62, [{"t": 0.6, "do": "enter_fade"}], "meditate", scale=0.9), TAPASVI(0.25, [{"t": 2.0, "do": "pranam"}])],
       transition="glide", camera=cam(0.5))
f.shot(9, place=SHIVTAP, cast=[TAPASVI(0.27, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.2, "do": "pranam"}])], transition="glide", camera=cam(0.4, 0.55, 0.06))
f.shot(10, place=KAIL, add=[{"piece": "flowers", "count": 14}], cast=[SHIVA(0.62, [{"t": 0.4, "do": "bless"}, {"t": 2.2, "do": "nod"}]), TAPASVI(0.25, [{"t": 1.2, "do": "kneel", "dur": 1}])],
       transition="glide", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(11, place=VEG, cast=[SHIVA(0.5, [{"t": 1.0, "do": "plant"}], scale=1.0)],
       transition="glide", sfx=[{"t": 0.4, "kind": "thunder"}], camera=cam(0.5, 0.4, 0.06, "rise"))
f.shot(12, place=KAIL, add=[{"piece": "stars"}], cast=[SHIVA(0.5, [{"t": 0.4, "do": "raise_arm"}, {"t": 2.0, "do": "bless"}], "darshan", scale=1.1)],
       transition="slit", sfx=[{"t": 0.4, "kind": "conch"}], camera=cam(0.5, 0.4, 0.06), thumb=True)
f.shot(13, place=KAIL, add=[{"piece": "mist"}], cast=[SHIVA(0.5, None, "meditate", scale=1.0)], transition="dissolve", camera=cam(0.5, 0.45, 0.04, "rise"))
f.shot(14, place=BINDU, cast=[TAPASVI(0.3, [{"t": 0.4, "do": "pranam"}, {"t": 2.2, "do": "raise_arm"}]), SHIVA(0.7, [{"t": 1.2, "do": "bless"}], scale=0.9)],
       transition="glide", title={"hindi": "बिंदुसर", "x": 0.2}, camera=cam(0.5))
f.shot(15, place=MAIDAN, cast=[BHAG(0.6, [{"t": 0.3, "do": "raise_arm"}], rides="rath", scale=0.9)],
       transition="glide", camera=cam(0.5, 0.5, 0.03, "pan_right"))
f.shot(16, place=GHAT, cast=[c("r1", "sage", 0.2, "right", None, [{"t": 0.4, "do": "pranam"}]),
       c("r2", "sage", 0.4, "right", {"color": "ochre"}, [{"t": 1.0, "do": "bow"}]), c("r3", "king", 0.74, "left", {"held": "none", "color": "cream"}, [{"t": 1.6, "do": "pranam"}])], transition="glide", camera=cam(0.5))
f.shot(17, place=RASA_B, cast=[BHAG(0.3, [{"t": 0.6, "do": "pranam"}, {"t": 2.2, "do": "raise_arm"}], opts={"color": "ochre"})], transition="glide", sfx=[{"t": 0.4, "kind": "bell"}], camera=cam(0.5))
f.shot(18, place=SWARGA, add=[{"piece": "flowers", "count": 30}],
       cast=[c(f"sg{i}", "warrior", 0.2 + 0.15 * i, "right", {"side": "indian", "held": "none"}, [{"t": 0.5 + 0.2 * i, "do": "fly", "to": 0.2 + 0.15 * i, "y": 0.56, "dur": 2.4}], scale=0.6) for i in range(5)],
       transition="glide", camera=cam(0.5, 0.4, 0.05, "rise"))
f.shot(19, place=SANJH, cast=[BHAG(0.4, [{"t": 0.4, "do": "pranam"}, {"t": 2.0, "do": "bow"}])], transition="glide", camera=cam(0.45))
f.shot(20, place=SWAR, add=[{"piece": "flowers", "count": 22}], cast=[SHIVA(0.5, [{"t": 0.6, "do": "bless"}], "darshan", scale=0.95)], transition="dissolve", camera=cam(0.5, 0.42))
f.shot(21, place=SANJH, cast=[SHIVA(0.5, None, "darshan", scale=0.95)], transition="dissolve",
       sfx=[{"t": 0.3, "kind": "bell"}], camera=cam(0.5, 0.42, 0.04))
f.save("Ganga Avataran")
