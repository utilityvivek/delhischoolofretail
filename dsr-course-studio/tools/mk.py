import json,sys
TAIL='''scenes = [{"type": "shots", "quiet": True, "from": "a1", "shots": SHOTS}]
spec = {"tempo": {k: 1.05 for k in ('narrator', 'narrator2', 'narrator3', 'narrator4')}, "lesson": {"title": "%s", "course": "%s", "lessonLabel": "%s", "tail": 5.4, "full": True, "subtitles": False, "mixed": True, "music": f"lessons/{SLUG}/mix.mp3", "musicVolume": 1}, "voices": {"narrator": "Viraj", %s, "ids": VO}, "lines": lines, "scenes": scenes}
save(SLUG, spec)
'''
VID=dict(narrator='FmBhnvP58BK0vz65OOj7',rohit='e7ZLhtmSbbkWc2nP51X6',ritu='u85ZUJcrmMUUrog2JcvZ',nikhil='sd5bV3QomAJtiGe812sZ',sharmaji='PboFIQ6kckfADmG3UQYF',meera='eBGZ6ogyEfEpTLS0qE9E',sneha='xccfcojYYGnqTTxwZEDU',kavita='EPxOXSi3HI8SSCmHimu3',arjun='hC0z6DOwpu8grDLQlXgI',sunita='JSZ6mrlwqYAjKBo9OVaS',mohan='xZp4zaaBzoWhWxxrcAij',maa='0ZjDCKQAZkSKq2ixUh7h',pihu='nUX4UWK0Tf1qh5zvFZWR',veer='bA58y3FqVI6b6gTNh0oT',joshi='iBRcUZbbi4hxPMzDCm71',dev='ejEbxInt9RlLEamjv6DW',tara='KYiVPerWcenyBTIvWbfY',desai='iLpGCYkFnnGoa4bBSlqm',master='zT03pEAEi0VHKciJODfn',raghav='X0Kc6dUd5Kws5uwEyOnL',bride='mg9npuuaf8WJphS6E0Rt',vikram='qDuRKMlYmrm8trt5QyBn',harpreet='jY0hmAM0C7rB85PzKWFO',
 bua='wSMP2ehaozb5I36yi8vg',nandini='mg9npuuaf8WJphS6E0Rt',lata='BXUKIxoBpejOSibmBoGx',gopal='uCVuFBGRrzqvWHmnQmVG',savitri='q1RcEXDXpiVKpD9oeCVh',meenal='ghpi8FRVUypa36itVJTW',ragmaa='cfZFkF7j9iAqT22UYROG',
 kajal='TXb68m09B5U6BTh8UMd5',ishani='y2H4TwIU5I2L0JXOdBeX',shruti='ZthnDvLLxYzM9qeFVSJe',himani='FtcqBL9uKtROtyotPjvE',khushi='2QngEjW15oh9oveUyLhm')   # from bua on: the jewellery course; from kajal on: the beauty course
NAME=dict(rohit=('Rohit','Niraj'),ritu=('Ritu','Shivani'),nikhil=('Nikhil','Dishant'),sharmaji=('Sharma ji','Sanjay'),meera=('Meera','Gauri'),sneha=('Sneha','Kanika'),kavita=('Kavita','Kavita'),arjun=('Arjun','Yash M'),sunita=('Sunita ji','AB'),mohan=('Mohan ji','Danish'),maa=('Maa','Usha'),pihu=('Pihu','Mini'),veer=('Veer','Kavya'),joshi=('Joshi ji','Joshi'),dev=('Dev','Dev'),tara=('Tara','Sia'),desai=('Desai ji','Nazir'),master=('Master ji','Raju'),raghav=('Raghav','Laksh'),bride=('Beti','Aisha'),vikram=('Vikram','Vikram'),harpreet=('Harpreet','Harpreet'),
 bua=('Bua ji','Dulari Didi'),nandini=('Nandini','Aisha'),lata=("Lata ma'am",'Reva'),gopal=('Gopal ji','Aman'),savitri=('Savitri ji','Savitri'),meenal=('Meenal','Geet M'),ragmaa=("Raghav's Maa",'Aparna'),
 kajal=('Kajal','Rhea'),ishani=('Ishani','Kanika N'),shruti=('Shruti ji','Kahani'),himani=('Himani','Yashvi G'),khushi=('Khushi','Saavi'))
PRE, COURSE = "bea", ("Beauty", "Beauty: Match, Don't Push")   # the file prefix and the course (short, long): change them for your course
def build(n, slug, title, about, L, sfx, music):
    """L: (id, who, take number, tag, devanagari, roman, gap)"""
    takes=[]; [takes.append((w,k)) for _,w,k,*_ in L if (w,k) not in takes]; who=[]; [who.append(w) for w,_ in takes if w not in who]
    v=lambda w,k: f"{w}_{k}"
    o=[f'#!/usr/bin/env python3',f'# {COURSE[1]}, lesson {n}: "{title}"',*('# '+a for a in about.strip().split('\n')),f'# python3 lessons/{PRE}{n}.py [order]','from lessonkit import *',f"SLUG = '{slug}'"]
    for w,k in takes: o.append(f"{v(w,k)} = V('{w}', {repr(NAME[w][0]) if w in NAME else None}, '{w}{'' if k==1 else k}')")
    o.append('lines = [')
    for i,w,k,tag,d,r,g in L: o.append(f" {v(w,k)}('{i}', {d!r}, {r!r}, {g}),")
    o.append(']'); o.append('VO = '+repr({w:VID[w] for w in who})); T={'c':'[calm] ','w':'[warmly] ','f':'[confident] ','s':'[serious] '}
    o.append('TAG = '+repr({i:T[t] for i,_,_,t,*_ in L})); o.append('record(SLUG, lines, VO, TAG)'); o.append("SHOTS = [shot({'at': 'a1'}, 'todo', (1, 1.05))]")
    o.append(TAIL%(title,*COURSE,', '.join(f'"{NAME[w][0]}": "{NAME[w][1]}"' for w in who if w in NAME))); open(f'lessons/{PRE}{n}.py','w').write('\n'.join(o))
    import subprocess; r_=subprocess.run(['python3',f'lessons/{PRE}{n}.py','order'],capture_output=True,text=True); print(r_.stdout.strip()[-260:], r_.stderr.strip()[-400:])
    f=f'videos/public/lessons/{slug}/order.json'; j=json.load(open(f)); j['sfx']=sfx; j['music']=music; json.dump(j,open(f,'w'),ensure_ascii=False,indent=1)
END=' Starts immediately at full level, no silent intro. Even energy. Leaves room for a speaking voice. No vocals.'
