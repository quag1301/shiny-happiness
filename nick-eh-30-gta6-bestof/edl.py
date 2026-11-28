# Each seg: cid, a, b, caps, opts.  a/b: float = window-relative secs; str = phrase (a->phrase start, b->phrase end)
# caps: list of phrases (Nick's lines) to caption.  opts: censor, day, tag
D=[]
def S(cid,a,b,caps=(),**o): D.append(dict(cid=cid,a=a,b=b,caps=list(caps),**o))
def CARD(kind,**o): D.append(dict(card=kind,**o))

# ---------- COLD OPEN ----------
S(110,"hey everyone its nick a30 here","grand theft auto 6",["Hey everyone, it's Nick Eh 30 here|hey everyone its nick a30 here","welcome to my family-friendly playthrough of Grand Theft Auto 6"],day=0)
S(72,4.0,15.5,[],day=0,tag="10 DAYS LATER...")
S(63,"see your friend right there","you will be joining him",["See your friend right there?","You will be joining him."],day=0)
CARD("title")

# ---------- DAY 1 ----------
CARD("day",day=1,sub="THE PROMISE")
S(110,"ladies and gentlemen this is the day","most familyfriendly way possible",["Ladies and gentlemen, this is the day!","We got our Fortnite controller to play GTA 6.","That's right, we are going non-family-friendly mode.","Well, I'm gonna be family-friendly.","I'm gonna play GTA in the most family-friendly way possible"],day=1)
S(110,"oh gosh please be family friendly","please let the first mission be family friendly",["Oh gosh, please be family friendly.","Please, please let the first mission be family friendly."],day=1)
S(110,"dismemberment you know","3 out of 3",["Dismemberment, you know what, screw it, we're going all in.","Blood and gore, 3 out of 3."],day=1,tag="*settings menu*")
S(6,"just pay up lady","my bad",["Did I kill her?","I didn't mean to do that.","My bad."],day=1)
S(7,0.0,9.6,["Oh my God!","Oh, I did not expect that!","Oh my God, I'm so sorry, I did not expect that."],day=1)
S(13,"please keep it family friendly","please be jason",["Please keep it family friendly.","Please let this door be family friendly.","Please, in all things family friendly, please be Jason."],day=1,censor=True)
S(13,"whoa what the","family friendly eyes",["Whoa, what the fuck? My family friendly eyes."],day=1,censor=True)
S(10,16.5,32.5,[],day=1,censor=True,tag="chat called this clip \"NicholasEh30\"")

# ---------- DAY 2 ----------
CARD("day",day=2,sub="IT'S JUST A GAME, RIGHT?")
S(15,42.0,"what have i done we gotta get out of here",["Oh my God, this is not family friendly.","That is not family-friendly.","Oh my God, what have I done? What have I done?"],day=2)
S(16,"shes saying help now","what was i gonna do chase her",["She's saying help now.","Give me the wallet!","What was I gonna do, chase her?"],day=2)
S(18,"and im not even driving familyfriendly","and im not crashing",["And I'm not even driving family-friendly.","This is the least family-friendly you will ever see me, and I'm not crashing."],day=2)
S(18,15.6,"i think that would have saved me",["Wheelie!","Oh my God! Oh, I'm dead.","My back.","Oh, I should have wore a helmet. I think that would have saved me."],day=2)

# ---------- DAY 3 ----------
CARD("day",day=3,sub="CONSEQUENCES? NEVER HEARD OF THEM")
S(22,0.0,22.0,[],day=3,tag="\"Motorcycle incident\"")
S(23,17.5,"i should have just shot her",["Oh no way!","That was kind of sad.","I should have just shot her."],day=3)

# ---------- DAY 4 ----------
CARD("day",day=4,sub="THE VILLAIN ARC")
S(30,"its telling me to help mia now","you aint getting your help",["It's telling me to help Mia now. Kind of don't want to.","My villain arc starts now.","You ain't getting your help."],day=4)
S(32,"look what you made me do","look what you made me do",["Look what you made me do."],day=4,occ_b=1)
S(32,"dang this could have went","all i needed was 20",["Dang, this could have went a completely different way if I had $20.","All I needed was $20."],day=4)
S(33,"clean that blood off the street","allow me to show you",["Clean that blood off the street.","Well, allow me to show you."],day=4)

# ---------- DAY 5 ----------
CARD("day",day=5,sub="NO COMMENT")
S(39,"okay so wait if i get stranded now","i mean sugar maybe",["Okay, so wait, if I get stranded now, will Dogman save me with my wad of cocaine?","Family friend- I mean, Sugar, maybe."],day=5)
S(51,"i can see why my parents","oh my god i pressed participate",["I can see why my parents didn't let me play GTA as a kid.","I can totally see why.","We gotta like cut this scene.","Oh my god, I pressed participate."],day=5,censor=True)
S(52,"im sorry about that guys","back to familyfriendly gta 6",["I'm sorry about that, guys.","Back to family-friendly GTA 6."],day=5)

# ---------- DAY 6 ----------
CARD("day",day=6,sub="\"STILL FAMILY FRIENDLY\"")
S(53,8.5,"dont tell anyone",["Sorry guys, hungry gator.","Hey, don't tell anyone I did that, guys.","I'm still family friendly, okay?","Don't clip it, don't share it, don't tell anyone."],day=6,occ_b=1)
S(54,"excuse me sir","i cant stand for that",["Excuse me, sir, you are not keeping it family friendly on these roads.","You know, I can't stand for that."],day=6)
S(55,"tell all your friends","slow it down",["Tell all your friends, slow it down.","Keep it family friendly and slow it down."],day=6,occ_b=2)
S(56,52.0,76.0,["Grandpa!","Grandpa, where do you think you're going?","You're getting the Nick Eh 30 classic.|youre getting the nick a30 classic"],day=6)
S(62,"why is everyone so nonfamily friendly","most family friendly person here",["Why is everyone so non-family friendly, bro?","I'm like the most family friendly person here."],day=6)
S(65,"even lucia knows","fully gone unfamily friendly",["Even Lucia knows what I'm doing is wrong.","Dang, bro, that's how you know I've fully gone unfamily friendly."],day=6)

# ---------- DAY 7 ----------
CARD("day",day=7,sub="PSYCHO")
S(72,2.0,19.5,[],day=7,tag="clipped 9,900 times...")
S(72,"how twitter thinks i react","react to doing this",["How Twitter thinks I react to doing this."],day=7)
S(72,"now you guys got the actual version","dont send that to twitter",["Now you guys got the actual version.","Don't send that to Twitter."],day=7)
S(71,"no no no no i wouldnt",54.0,["I wouldn't, I wouldn't, I wouldn't.","Nah, I'm just playing, I'm just playing."],day=7)
S(71,"hey thats not family friendly","hey thats not family friendly",["Hey, that's not family friendly!"],day=7)
S(80,"you see that sacrifice","i dont know what is",["Sacrifice. It's talking to me.","So that's what we gotta do.","If this wasn't meant for me, I don't know what is."],day=7)
S(80,"im sorry you are now my sacrifice","im sorry in advance",["I'm sorry, you are now my sacrifice.","I'm sorry in advance."],day=7)
S(82,"this is a familyfriendly emergency","has started",["This is a family-friendly emergency.","Everybody exit the beach.","The family-friendly emergency has started."],day=7)

# ---------- DAY 8 ----------
CARD("day",day=8,sub="NO WITNESSES")
S(85,"wait you know the beautiful thing","witness anything",["You know the beautiful thing about being out here, guys?","It's secluded and no one's around to witness anything."],day=8)
S(89,"im gonna make her get","anyones ever tried this before",["I'm gonna make her get out on the electric stuff.","She might die, so I'm gonna save, but I think this will be funny.","I don't think anyone's ever tried this before."],day=8)
S(91,"i sent lucia to jail","my bad",["I sent Lucia to jail, my bad."],day=8)
S(93,"they dont know who did it","run right by the cops",["They don't know who did it.","Look, I can run right by the cops."],day=8)

# ---------- DAY 9 ----------
CARD("day",day=9,sub="THE VICE CITY REAPER")
S(96,"now itd be a real shame","thrown off",["Now it'd be a real shame if these doors were to somehow come open","while we were moving with people inside","and, um, you know, someone were to get thrown off."],day=9)
S(99,"you should totally try","using your brain like that",["\"You should totally try to push a human into a propeller\"","That's a good idea.","See, I like when you guys are using your brain like that."],day=9,tag="*reading chat*")
S(101,"im so sorry you had to witness that","youre joining your friend",["I'm so sorry you had to witness that, bro.","Don't worry, there won't be any more weeks left for you after this.","You're joining your friend."],day=9)
S(101,"vice city reaper strikes again","vice city reaper strikes again",["Vice City Reaper strikes again."],day=9)

# ---------- DAY 10 ----------
CARD("day",day=10,sub="FULL MONSTER")
S(105,"all right tootsie tootsie","gta is really rubbing off on me",["GTA is really rubbing off on me."],day=10)
S(111,"all right guys have an amazing","keep on being awesome",["All right guys, have an amazing rest of your Friday.","Never back down, never give up, and keep on being awesome."],day=10)
CARD("end")
