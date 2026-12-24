# The people

One cast for all courses. Learners meet the same people again, so keep their looks, voices and history. `LOOK` in `videos/scripts/three-d/kit/people.py` holds every
detail of the bodies; never change a face or hair.

## The team
| Name (key) | Who | Voice (ElevenLabs id) | Looks | Has lived through |
|---|---|---|---|---|
| **Neha** (`neha`; as supervisor `nehasup`) | Warm, careful, honest; becomes a supervisor | Pooja `Kst5kC1XP2R4S1YqEtCL` | ponytail, blue polo, gold bangle | found the sticker on the QR; nearly passed on a fake note, then stopped one politely; promoted in "First-Time Supervisor" |
| **Rohit** (`rohit`) | Fast, proud, generous; learns by losing | Niraj `e7ZLhtmSbbkWc2nP51X6` | glasses, short hair, black polo, watch | double-scanned Sharma ji's oil; gave a friend a discount and lost Meera's trust, then won it back with a 50 paise coin |
| **Priya** (`priya`) | Cheerful, quick, everybody's friend | Tarini `FFmp1h1BMl0iVHA0JxrI` | curly hair, light-blue polo, two bangles | taught Rohit the billing order; took a lamp back without writing the reason; Neha's best friend, joined on the same day |
| **Ritu** (`ritu`) | Polite, anxious to please | Shivani `u85ZUJcrmMUUrog2JcvZ` | bun, black polo, watch | trusted a screenshot; doubted an honest customer; paid closing differences from her salary |
| **Nikhil** (staff `nikhilstaff`) | Young, kind, straightforward | Dishant `sd5bV3QomAJtiGe812sZ` | side parting, glasses, black polo, watch | entered Sharma ji's PIN and was doubted for two days |
| **Harpreet** (`harpreet`) | Senior supervisor; gentle, asks one question; once passed on a fake note that reached his own mother | Jiten `jY0hmAM0C7rB85PzKWFO` | maroon turban, beard, navy jacket, kada | approves refunds, notices what is too perfect |
| **Vikram** (`vikram`) | Supervisor; calm, exact | Taksh `qDuRKMlYmrm8trt5QyBn` | moustache, dark polo | taught "bharosa sirf apni screen par"; asked where the lamp was |

## The customers
| Name (key) | Who | Voice |
|---|---|---|
| **Sharma ji** (`sharmaji`) | older man, dignified, never complains | Sanjay `PboFIQ6kckfADmG3UQYF` |
| **Meera** (`meera`) | regular for three years, notices everything | Gauri `eBGZ6ogyEfEpTLS0qE9E` |
| **Sneha** (`sneha`) | direct, has been doubted once and remembers | Kanika `xccfcojYYGnqTTxwZEDU` |
| **Kavita** (`kavita`) | mother of a schoolgirl | Kavita `EPxOXSi3HI8SSCmHimu3` |
| **Arjun** (`arjun`) | Rohit's old friend | Yash M `hC0z6DOwpu8grDLQlXgI` |
| **Anjali** (`anjali`), **Nikhil** as a customer (`nikhil`) | in queues | Shivani / Dishant |
| **Maa** (`maa`; Harpreet's mother `harmaa` in `cash_notes.py`) | | Usha `0ZjDCKQAZkSKq2ixUh7h` |

**Narrator:** Viraj `FmBhnvP58BK0vz65OOj7`, always. **Sound box:** Riya `ZI6I4a3UGgs1DXxqWjBV` with `radio=True`. **A stranger who cheats:** Srikant `WeK8ylKjTV2trMlayizC`,
only ever a hand or a back, never one of the cast.

## Casting
- Give the mistake to somebody whose nature explains it, and spread the mistakes: everyone has had one, nobody is "the bad one".
- A person who failed in one lesson is wiser in the next.
- Neha as a supervisor wears the badge with the lime "Supervisor" band (`nehasup`). In courses about other jobs she wears the old badge.
- Someone's hand must be theirs: watch for Rohit, Ritu, Nikhil; bangles for Neha, Priya, Kavita, Meera.

## New facts from "Selling Without Pressure"
- **Nikhil** (lead of the course): in his first week a customer asked something he could not answer; since then he learnt product brochures by heart every night. Now he says one benefit that fits the customer. At home: `nikhome` in `kit/swp1.py` (green T-shirt, no badge).
- **Sharma ji**: forgets the tea on the gas; burnt a pan, and told nobody at home but Nikhil. Bought the electric kettle.
- **Mohan ji** (`mohan`; build him with `guard(...)` in `kit/swp2.py`; voice Danish `xZp4zaaBzoWhWxxrcAij`): security guard at Mall Gate 1, blue uniform, cap, grey moustache. Says "Good morning, beta" to Nikhil every day. Hides small troubles from his daughter. Wears the black cushioned shoes now.
- **Anjali** (`anjali`, voice Shivani): Mohan ji's daughter. Gave him white shoes as a gift, then exchanged them for the right ones. She does not know that he had talked to Nikhil.
- **Nikhil** loves the white best-seller shoes himself. He keeps a promise, and now asks 2 questions before he suggests anything.
- **Pihu** (`pihu`, voice "Mini" `nUX4UWK0Tf1qh5zvFZWR`): Kavita's daughter, about 7. Build her with `child(...)` in `kit/swp3.py`: two hair buns with ribbons, yellow dance dress. `child=1` in `LOOK` gives a child's body. Danced on stage for the first time at the school's Annual Day.
- **Kavita** missed that dance because her camera had no memory card. She was not angry; she asked one question. Her sitting room: `home()` in `kit/swp3.py`.
- **Arjun** left without a camera because Nikhil pushed a bag, a tripod and a cleaning kit. **Sneha** bought a torch and said no to batteries; Nikhil did not ask twice.
- **Rohit** believed that showing the lower-price option insults a customer. He keeps a diary; three rules in it: show both options, explain the difference in simple words, let the customer choose.
- **Maa** (`maa`, voice Usha) is Rohit's mother from now on. She lives alone in another city, needs one small bowl of chutney a day, and calls him "beta" and "aap". Her kitchen: `kitchen()` in `kit/swp4.py`. She has the simple 500 watt mixer.
- **Sunita ji** (`sunita` in `kit/swp4.py`, voice AB `JSZ6mrlwqYAjKBo9OVaS`): a grandmother with round glasses, plum kurti, pale dupatta. She put her grandson's tiffin box back because the mixer cost too much, and said nothing.
- **Meera**: 6 people at home; chose the 750 watt mixer herself.
- **Ritu** cannot bear it when a customer is embarrassed about money. So she used to answer "yeh bahut expensive hai" with a lower-price product, at once and kindly, and never asked why. Since Veer she asks first: "Kya main jaan sakti hoon, yeh aapko expensive kyun lag raha hai?" She never learnt why Sneha left.
- **Sneha** is a hospital nurse on night duty (`snehan` in `kit/swp5.py`: teal uniform, name badge). She spends on her little brother and says "bahut expensive" about anything for herself, without a reason.
- **Veer** (`veer` in his school uniform, `veerh` at home in a yellow T-shirt; voice "Kavya" `bA58y3FqVI6b6gTNh0oT`): 9, Sneha's brother. Build him with `boy(...)` in `kit/swp5.py`. Saved in a gullak for a cricket bat and bought his Didi a flask with it. She once bought him a red bicycle "without looking at the price". Their room: `flat()`, the hospital at night: `hosp`.
- **Mohan ji** has the steel bottle for ₹399. **Arjun** compares with online prices; he got an honest answer from Ritu (500 ml against 1 litre).
- **Nikhil as a boy** (`chota` in `kit/swp6.py`: 9, school shirt, blue tie, the same side parting and glasses): at home he was compared with "Sharma ji ka beta" all the time. That is why a lower online price used to hurt him, and why he ran down other stores. Now he says "Aap sahi keh rahe hain, sir. Online price kam hai", and gives his 3 true reasons: try it here, take it home today, "yahan koi baat sunta hai" (the third one is Sharma ji's own).
- **Sunita ji's daughter** (`kiran` in `kit/swp6.py`, never speaks, her name is never said): bun, maroon polo without lime. Works in the electronics store on the other side of the mall corridor (`mallfront()`: navy sign, not ours). She sent her mother to Nikhil because her own store has no demo speaker.
- **Sharma ji's son** (`sbeta`, voice Neeraj `H9oourY5nVeVuzarh4D5`, used directly from the public library): his father 35 years younger: the same moustache, hairline and round glasses, black hair, light-blue shirt, maroon tie. He never says his name, only "Main, Sharma ji ka beta hoon". His father compares him with Nikhil every day. Whether he is the boy from Nikhil's childhood stays open: that is the joke.
- **Rohit** liked the direct question "Aapko yeh ring leni hai, ya nahi?" because it saves time. He lost Arjun in the evening and Sneha the next morning with the same sentence. He learnt the small question as a customer himself, at the coffee counter: "Hot, ya cold? Regular, ya large?" Nobody told him, and nobody asked him the big question. He is the only one who knew that both of them had looked at the same ring, and he told neither of them.
- **Arjun and Sneha are engaged** (since lesson 7). They were good friends who loved each other and never said it: he was afraid of a "no", she believed that he would never ask because she looks after Veer. He did not ask "will you marry me"; he asked "Hamara ghar, aapke hospital ke paas hona chahiye, ya Veer ke school ke paas?" and she answered "Veer ke school ke paas." Veer will live with them. Sneha likes blue. The ring is hers: she had tried it on before he bought it.
- **The voice at the coffee counter** is Riya without `radio`, never seen.
- **Joshi ji** (`joshi`; with his old cap and bag `joshic`, 35 years ago in uniform `joshiu`; build from `kit/swp8.py`; voice id in `tools/mk.py`): a retired postman, white hair, khaki jacket. "Postman, message deliver kiye bina, ghar nahi jaata." Lives alone, got only OTPs on his phone until a birthday message for somebody else reached him. Meera sends him a birthday message every 12 August. Bought his smartphone from Dev; his first own message was "Daak, aa gayi hai!"
- **Meera's husband** works on a ship and calls from unknown numbers; he is never seen, only the ship at night (`ship`) and its picture on her wall. She keeps his 214 voice messages (Electronics 7); at the end there are 215. Her number ends in 9, not 7. She bakes wedding cakes at home (Electronics 1) and stood in the store at night with a cake of three layers that did not fit into the new fridge.
- **Dev** (`dev`; until yesterday the trolley helper `devo`; `kit/swp9.py`): the youngest salesman, short hair, black polo. The only one who knew Kavita's name, because she had thanked him by name in the parking. **Monu** (`monu`) has his old job. Dev learnt: one second item, not three; the demo belongs to the customer's hand (his own hands stay behind his back); old data is deleted only by the customer.
- **Anjali** works in Chennai since her interview (blazer and light cotton). Every evening at 9 she and Mohan ji have dinner on a video call.
- **Mohan ji** has his first smartphone, its phone holder for a car stands on his dining table. At the staff gate he checks every ID card, every day, also Nikhil's: "Haan, beta. Par check, roz karta hoon." His uniform is always pressed.
- **Arjun and Sneha are married.** Veer lives with them; their living room with the TV, the orange sofa and Veer's drawing is `room6()` in `kit/eiskit.py`. Her hands are dry from washing them at the hospital; in the wedding photos she does not hide them any more.
- **Rohit's Maa** came to visit him at work (Electronics 2). She says "bahut achha" to everything he says, "kyunki, aap bol rahe the". RAM is the four burners of her stove.
- **Rohit** told Arjun "sab kuch covered hai" about a protection plan and Arjun paid for the broken TV. "Ball aapki thi. Par galat sentence, mera tha." Veer broke it with a cricket ball. In Electronics 8 he, Nikhil and Dev each give a right answer that does not help.
- **Kavita** works on the helpline of an EMI company (`kavh`: with a headset; the room is `office_()`). She knew the processing fee all the time. Her new TV went dark for five days; Ritu was the first one who asked "Company ne, kya kaha?"
- **Ritu** says all five numbers of an EMI before the bill, and calls back at 12 when she has said 12.


## New facts from "Fashion: Fitting Room to Billing" (looks in `kit/faskit.py`)
- **Tara** (`tara`, voice Sia `KYiVPerWcenyBTIvWbfY`): her first job. Bob, round glasses, badge "Tara". Did not like to count clothes in front of customers; took a jacket back and looked only at the price tag. She learns by saying things aloud.
- **Desai ji** (`desai`, in the wedding shirt `desaiw`, 30 years younger `desaiy`; voice Nazir `iLpGCYkFnnGoa4bBSlqm`): cannot see, dark round glasses, white hair. The owner wants him blind, as in the story, and his glasses smooth: each lens is one soft dome with a thin metal rim (`darkglasses` in `kit/faskit.py`), never with a point in the middle. Checked cloth in a textile mill for 30 years. His daughter (`bride`, voice Aisha `mg9npuuaf8WJphS6E0Rt`) has just married.
- **Master ji** (`master`, voice Raju `zT03pEAEi0VHKciJODfn`): the tailor of the store, grey hair, moustache, green shirt, a yellow tape round his neck. Folds cloth in and never cuts it, so there is always a way back. Works until midnight when somebody promises "kal".
- **Raghav** (`raghav`, with the jacket `raghavj`; voice Laksh `X0Kc6dUd5Kws5uwEyOnL`): looking for his first job; bought the same navy jacket twice.
- **Arjun** cannot tell red from green, since childhood; at college the class laughed, Rohit loudest. He owns nine white shirts (`arjunw`) and since then one navy jacket (`arjunj`). **Sneha** got the Best Nurse Award (`snehaa`). Rohit and Arjun wear one red and one green sock each on purpose.
- **Kavita** cut out every size label because she thought her size was wrong. Since Ritu measured her, she leaves them in.
- **Joshi ji**: his left shoulder is lower, from the letter bag. He was called on stage at the post office's function; his coat is blue-grey (`joshif`).
- **Sunita ji** wears a maroon cardigan under her shawl (`sunitas`, shawl open `sunitao`, before the trial `sunitap`).
- **Ritu** found a fourth hook with a black dot in trial room 3. Sneha does not know it.

## New facts from "Jewellery: Sell With Trust" (looks in `kit/jewkit.py`)
- **Bua ji** (`bua`, voice `wSMP2ehaozb5I36yi8vg`): Gopal ji's sister, so Nandini's husband's aunt: Gopal ji, Savitri ji, Meenal, Nandini and Bua ji are one family. Glasses on a chain, jasmine in her bun, pink and orange, a gold laddoo box under her arm. Loud and warm, reads everything aloud, says sorry in front of the whole family. She wants the heavy necklace.
- **Nandini** (`nandini`, voice Aisha, the same as `bride`): Desai ji's daughter, married a few weeks ago into Gopal ji's family. Her 750 ring is from her father.
- **Lata ma'am** (`lata`, voice `BXUKIxoBpejOSibmBoGx`): retired maths teacher, silver bun, blue dupatta, a red pen in her brown bag. "Steps, kahaan hain?"
- **Gopal ji** (`gopal`, 25 years younger `gopaly`; voice `uCVuFBGRrzqvWHmnQmVG`): has a dairy that began with two cows. White kurta, orange cloth round his neck, moustache. A jeweller once asked him "Paise hain?". Wrote his first cheque with us.
- **Savitri ji** (`savitri`, at the wedding `savitriw`, young `savitriy`; voice `q1RcEXDXpiVKpD9oeCVh`): his wife, the cloth over her hair. Sold her necklace for the first two cows. Counts everything in cows.
- **Meenal** (`meenal`, as the bride `meenalb`; voice `ghpi8FRVUypa36itVJTW`): their daughter, long braid, yellow. Married in December.
- **Raghav** has his first job and his first salary. **His Maa** (`ragmaa`, with the pendant `ragmaap`; voice `cfZFkF7j9iAqT22UYROG`): grey braid, blue. Tells every neighbour the full name: laboratory-grown diamond.
- **Joshi ji** never wore the ring his wife gave him. Inside it says "Ghar, jaldi aaiye."; he read it 35 years late. Keeps the ring.
- **Mohan ji** as a customer: `mohanp` (no uniform). Did a drill with Harpreet's permission. Buys a ring for Anjali.
- **Dev** says "main abhi poochkar aapko bataata hoon" since the laddoos. **Rohit** has a page with 10/10 on the wall of the store.
- **Sunita ji** let her wedding bangles be exchanged and never saw them again; since then everything happens in front of the customer.
- Jackets (Harpreet ji, Joshi ji, Arjun): since 24 Dec 2026 the sleeve starts as wide as the shoulder, so the puffed step at the top of the arm is gone. A jacket photographed before that day still has it: photograph the body again (`BODY=1`) before you use the shot.

## New facts from "Beauty: Match, Don't Push" (looks in `kit/beakit.py`)
- **Kajal** (`kajal`, voice Rhea `TXb68m09B5U6BTh8UMd5`): new in the beauty corner. Long braid, small gold nose pin, black polo, badge "Kajal". Speaks fast and with her whole heart: 500 words in three minutes. Learned to listen from a customer without a voice. Promised Khushi "seven days, guaranteed", because she saw tears, and told her the truth on the eighth day.
- **Ishani** (`ishani`; in the news studio with a red jacket `ishn`; with the wrong foundation `ishl`; voice Kanika N `y2H4TwIU5I2L0JXOdBeX`): reads the 8 o'clock news. Deep skin, curly hair, mustard kurti. Calm and exact.
- **Shruti ji** (`shruti`, on New Year's night `shrutis`; voice Kahani `ZthnDvLLxYzM9qeFVSJe`): a singer with one grey streak and jasmine in her bun, wine-red kurti. Almond allergy. Wrote on a pad for ten days; at midnight on 31 December she sings on the stage of the mall. Has humour.
- **Himani** (`himani`, in the ring `himanib`; voice Yashvi G `FtcqBL9uKtROtyotPjvE`): national boxing champion, blue tracksuit, ponytail, a small healed line across the outer end of one eyebrow: "mera medal". The poster in front of our store shows her. Her team buys here now. Never hide the line, never call it a flaw.
- **Khushi** (`khushi`, for the party `khuship`; voice Saavi `2QngEjW15oh9oveUyLhm`): 17, long brown hair, lilac T-shirt, pimples that nobody makes fun of. Calls Kajal "didi". She was at the party and nobody looked at her skin.
- **Dev's voice** is `ejEbxInt9RlLEamjv6DW` in all lessons (it was missing in this file).
- **Tara** had a light patch from her own two shades ("ek mera, ek aapka"). **Nikhil** wore the round glasses already as a schoolboy (`nikk`) and was teased for them. **Ritu** finds it rude to say no; she says it kindly now. **Vikram** marks one tester with training powder before he explains anything. **Rohit** once read only "January" and ran through the whole New Year crowd.
- **Kavita** had a rash from a cream (`kavr`). Dev had asked before he saved her number. **Pihu's doll** lives in a cream carton with the number B 4471; later in a new box, "Ghar No. 1".
