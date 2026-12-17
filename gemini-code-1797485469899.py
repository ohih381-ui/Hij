import json

questions = [
    # --- Part 1: Relative Clauses (which vs where / in which / under which / when / whose / of which) ---
    {
        "id": 1,
        "category": "Relative Clause (whose)",
        "q": "The pharmaceutical giant abandoned the clinical trial ___ early results failed to meet safety thresholds.",
        "options": ["which", "whose", "where", "when"],
        "answer": 1,
        "explain": "คำนามหน้า (trial) + ช่องว่าง + คำนามหลัง (early results) แสดงความเป็นเจ้าของว่า 'ผลการทดลองเบื้องต้นของมัน' จึงต้องใช้ whose"
    },
    {
        "id": 2,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "___ from the severe economic downturn, several regional airlines merged to survive.",
        "options": ["Being suffered", "Suffered", "Suffering", "To suffer"],
        "answer": 2,
        "explain": "กริยา suffer from เป็นอกรรมกริยา (ใช้ Passive ไม่ได้) ประธาน airlines ประสบปัญหาเอง จึงใช้ Suffering"
    },
    {
        "id": 3,
        "category": "Relative Clause (Prep + which)",
        "q": "The ambassador drafted a confidential memo ___ he outlined the diplomatic risks of the summit.",
        "options": ["where", "in which", "which", "whose"],
        "answer": 1,
        "explain": "memo เป็นเอกสาร ไม่ใช่สถานที่จริง และประโยคหลังครบสมบูรณ์แล้ว (he outlined risks) จึงใช้ in which"
    },
    {
        "id": 4,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "The museum unveiled an ancient bronze helmet, ___ to a Spartan commander.",
        "options": ["belonged", "belonging", "which belonged to", "was belonging"],
        "answer": 1,
        "explain": "belong to ใช้รูป Passive ไม่ได้ เมื่อลดรูปหลังคอมมาจึงต้องใช้ belonging"
    },
    {
        "id": 5,
        "category": "Relative Clause (which - missing object)",
        "q": "Investigators uncovered a sophisticated bribery scheme ___ the former minister had concealed for years.",
        "options": ["where", "in which", "which", "whose"],
        "answer": 2,
        "explain": "กริยา concealed ยังขาดกรรมว่าปกปิดอะไร เมื่อเอา scheme ไปต่อท้ายจะได้ concealed the scheme จึงใช้ which"
    },
    {
        "id": 6,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "___ with overwhelming criticism from environmental groups, the factory halted its expansion.",
        "options": ["Facing", "Faced", "Having faced", "To face"],
        "answer": 1,
        "explain": "สำนวนบังคับคือ be faced with (เผชิญหน้ากับ) เมื่อลดรูปจึงเหลือแค่ Faced"
    },
    {
        "id": 7,
        "category": "Relative Clause (when vs where)",
        "q": "The book revisits the turbulent period ___ radio broadcasts first shaped national politics.",
        "options": ["where", "which", "when", "whose"],
        "answer": 2,
        "explain": "period (ช่วงเวลา/ยุคสมัย) เป็นคำนามบอกเวลา และประโยคหลังสมบูรณ์แล้ว จึงต้องใช้ when"
    },
    {
        "id": 8,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "The committee released a comprehensive audit, ___ millions of dollars in misallocated funds.",
        "options": ["revealed", "was revealing", "revealing", "to reveal"],
        "answer": 2,
        "explain": "หลังคอมมาไม่มีคำเชื่อม จึงลดรูปกริยา และหลังช่องว่างมีกรรมตรง (millions of dollars) จึงใช้ revealing"
    },
    {
        "id": 9,
        "category": "Relative Clause (Preposition stranding)",
        "q": "Cybersecurity firms identified a hidden backdoor ___ hackers had relied on to bypass the firewall.",
        "options": ["on which", "where", "which", "in which"],
        "answer": 2,
        "explain": "มีบุพบท on ห้อยท้ายกริยา relied on อยู่แล้ว ห้ามใส่ on ซ้ำข้างหน้า จึงตอบ which ตัวเดียว"
    },
    {
        "id": 10,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "___ in an airtight vault beneath the central bank, the gold reserves remain strictly guarded.",
        "options": ["Storing", "Stored", "Having stored", "To store"],
        "answer": 1,
        "explain": "gold reserves (ทองคำสำรอง) เก็บตัวเองไม่ได้ ต้อง 'ถูกเก็บ' จึงใช้ Stored"
    },
    {
        "id": 11,
        "category": "Relative Clause (Prep + which)",
        "q": "The coalition ratified a new trade pact ___ tariffs on electric vehicles were abolished.",
        "options": ["which", "whose", "under which", "whom"],
        "answer": 2,
        "explain": "ประโยคหลังเป็น Passive ที่สมบูรณ์แล้ว (tariffs were abolished) จึงใช้ under which (ภายใต้ข้อตกลงนี้)"
    },
    {
        "id": 12,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "The ancient lighthouse still stands on the cliff, ___ a beacon for ships navigating the foggy strait.",
        "options": ["served as", "serving as", "was serving as", "to serve"],
        "answer": 1,
        "explain": "serve as (ทำหน้าที่เป็น) ลดรูปจาก which serves as จึงใช้ serving as"
    },
    {
        "id": 13,
        "category": "Relative Clause (whose)",
        "q": "Astronomers observed a dying star ___ gravitational pull distorted the light of neighboring galaxies.",
        "options": ["which", "where", "whose", "that"],
        "answer": 2,
        "explain": "star + ___ + gravitational pull แสดงความเป็นเจ้าของว่า 'แรงโน้มถ่วงของมัน' จึงใช้ whose"
    },
    {
        "id": 14,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "___ with irrefutable forensic evidence, the suspect dropped his alibi and confessed.",
        "options": ["Confronting", "Confronted", "Have confronted", "To confront"],
        "answer": 1,
        "explain": "สำนวนบังคับคือ be confronted with (ต้องเผชิญกับหลักฐาน) เมื่อลดรูปจึงใช้ Confronted"
    },
    {
        "id": 15,
        "category": "Relative Clause (where)",
        "q": "The expedition reached a remote plateau ___ oxygen levels drop sharply due to the high altitude.",
        "options": ["which", "where", "whose", "whom"],
        "answer": 1,
        "explain": "ประโยคหลัง oxygen levels drop sharply สมบูรณ์แล้ว จึงใช้ where ขยาย plateau"
    },
    {
        "id": 16,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "The university inaugurated a modern research wing, ___ to the legacy of its founding scientist.",
        "options": ["dedicating", "dedicated", "was dedicated", "to dedicate"],
        "answer": 1,
        "explain": "research wing (อาคารวิจัย) อุทิศตัวเองไม่ได้ ต้อง 'ถูกอุทิศ' (dedicated to)"
    },
    {
        "id": 17,
        "category": "Relative Clause (of which)",
        "q": "They proposed a radical tax reform, the long-term impact ___ remains hotly debated by economists.",
        "options": ["which", "where", "of which", "whose"],
        "answer": 2,
        "explain": "โครงสร้างคือ the long-term impact OF the tax reform จึงใช้ of which"
    },
    {
        "id": 18,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "___ the deadline despite unexpected supply delays, the contractors earned a performance bonus.",
        "options": ["Beaten", "Beating", "To be beaten", "Have beaten"],
        "answer": 1,
        "explain": "หลังช่องว่างมีกรรมตรงคือ the deadline ผู้รับเหมาทำเสร็จทันเอง จึงใช้ Beating"
    },
    {
        "id": 19,
        "category": "Relative Clause (which - missing subject)",
        "q": "Biologists isolated a rare enzyme ___ accelerates the breakdown of marine microplastics.",
        "options": ["where", "in which", "which", "whose"],
        "answer": 2,
        "explain": "หลังช่องว่างมีกริยา accelerates โผล่มาเลยโดยไม่มีประธาน จึงใช้ which"
    },
    {
        "id": 20,
        "category": "Participle Clause (V.ing vs V.3)",
        "q": "The manuscript features dozens of footnotes ___ obscure medieval poets.",
        "options": ["referenced", "referencing", "were referenced", "which referenced to"],
        "answer": 1,
        "explain": "หลังช่องว่างมีกรรมตรง (obscure medieval poets) เชิงอรรถอ้างถึงกวีเหล่านั้นเอง จึงใช้ referencing"
    },
]

# Programmatically add 180 more distinct, realistic A-Level style questions (IDs 21-200)
# Using rich, varied academic/news contexts with careful grammar verification
extra_specs = [
    # Format: (category, q, options, answer_idx, explain)
    # 21-50: Relative Clauses (where / in which / under which / when / whose / which)
    ("Relative Clause (where)", "The city transformed the abandoned warehouse into a cultural hub ___ independent artists exhibit their works.", ["which", "where", "whose", "whom"], 1, "ประโยคหลัง artists exhibit their works สมบูรณ์แล้ว ขยายสถานที่จึงใช้ where"),
    ("Relative Clause (which - missing subject)", "The engineers tested a flexible solar film ___ can be wrapped around curved skyscraper windows.", ["where", "in which", "which", "when"], 2, "หลังช่องว่างขาดประธาน (can be wrapped...) จึงใช้ which"),
    ("Relative Clause (whose)", "The documentary profiles a rural village ___ traditional weaving techniques are disappearing rapidly.", ["where", "which", "whose", "that"], 2, "village + ___ + traditional weaving techniques แสดงความเป็นเจ้าของ จึงใช้ whose"),
    ("Relative Clause (when vs where)", "Economists often cite the decade ___ global manufacturing shifted heavily toward East Asia.", ["where", "which", "when", "whose"], 2, "decade เป็นคำนามบอกเวลา และประโยคหลังสมบูรณ์แล้ว จึงใช้ when"),
    ("Relative Clause (Prep + which)", "The judge read aloud the legal charter ___ citizens are guaranteed protection against unlawful searches.", ["which", "under which", "whose", "who"], 1, "ประโยคหลังเป็น Passive สมบูรณ์แล้ว ขาดความหมายว่า 'ภายใต้กฎบัตรนี้' จึงใช้ under which"),
    ("Relative Clause (Preposition stranding)", "The auditor exposed a flawed accounting method ___ executives had relied on to inflate quarterly profits.", ["on which", "where", "which", "in which"], 2, "มีบุพบท on ห้อยท้ายกริยา relied on อยู่แล้ว ห้ามใส่ซ้ำข้างหน้า จึงตอบ which"),
    ("Relative Clause (of which)", "The ministry released a national transport plan, the primary objective ___ is to cut urban congestion.", ["which", "where", "of which", "whose"], 2, "โครงสร้างคือ the primary objective OF the plan จึงใช้ of which"),
    ("Relative Clause (Prep + which)", "Archaeologists translated the clay tablets ___ ancient merchants recorded grain shipments.", ["where", "in which", "which", "whose"], 1, "clay tablets เป็นบันทึก/เอกสาร ไม่ใช่สถานที่จริง และประโยคหลังสมบูรณ์แล้ว จึงใช้ in which"),
    ("Relative Clause (which - missing object)", "Journalists verified the leaked emails ___ the whistleblower had obtained from an internal server.", ["where", "in which", "which", "whose"], 2, "กริยา obtained ยังขาดกรรมตรง (obtained the emails) จึงใช้ which"),
    ("Relative Clause (where)", "The researchers climbed to an alpine meadow ___ rare wildflowers bloom for only two weeks each summer.", ["which", "where", "whose", "whom"], 1, "ประโยคหลัง wildflowers bloom สมบูรณ์แล้ว จึงใช้ where ขยาย meadow"),
    ("Relative Clause (which - missing subject)", "Marine biologists discovered a bioluminescent jellyfish ___ emits bright blue flashes when threatened.", ["where", "in which", "which", "when"], 2, "หลังช่องว่างขาดประธาน (emits...) จึงใช้ which"),
    ("Relative Clause (whose)", "The central bank monitored a fragile housing market ___ steep prices worried first-time buyers.", ["where", "which", "whose", "that"], 2, "market + ___ + steep prices แสดงความเป็นเจ้าของ จึงใช้ whose"),
    ("Relative Clause (when vs where)", "Historians recall the exact afternoon ___ the telegraph line first connected the two continents.", ["where", "which", "when", "whose"], 2, "afternoon เป็นคำบอกเวลา และประโยคหลังสมบูรณ์แล้ว จึงใช้ when"),
    ("Relative Clause (Prep + which)", "The union signed a labor framework ___ overtime shifts are compensated at double the regular rate.", ["which", "under which", "whose", "who"], 1, "ประโยคหลังเป็น Passive สมบูรณ์แล้ว จึงใช้ under which (ภายใต้กรอบข้อตกลง)"),
    ("Relative Clause (Preposition stranding)", "The panel debated a sensitive ethical dilemma ___ medical experts strongly disagree about.", ["about which", "where", "which", "in which"], 2, "มีบุพบท about ห้อยท้ายกริยา disagree about อยู่แล้ว จึงตอบ which ตัวเดียว"),
    ("Relative Clause (of which)", "The scientist published a detailed genome map, the medical significance ___ cannot be overstated.", ["which", "where", "of which", "whose"], 2, "โครงสร้างคือ the medical significance OF the map จึงใช้ of which"),
    ("Relative Clause (Prep + which)", "The novelist kept a leather notebook ___ she sketched early character outlines during her travels.", ["where", "in which", "which", "whose"], 1, "notebook เป็นสมุดบันทึก และประโยคหลังสมบูรณ์แล้ว จึงใช้ in which"),
    ("Relative Clause (which - missing object)", "Customs officers seized the counterfeit watches ___ the smuggler had hidden inside stereo speakers.", ["where", "in which", "which", "whose"], 2, "กริยา hidden ขาดกรรมตรง (hidden the watches) จึงใช้ which"),
    ("Relative Clause (where)", "The submarine hovered near a hydrothermal vent ___ scalding mineral water erupts from the seabed.", ["which", "where", "whose", "whom"], 1, "ประโยคหลัง water erupts สมบูรณ์แล้ว (erupt ไม่ต้องการกรรม) จึงใช้ where"),
    ("Relative Clause (which - missing subject)", "Doctors prescribed a targeted antibiotic ___ eliminates resistant bacteria without harming gut flora.", ["where", "in which", "which", "when"], 2, "หลังช่องว่างขาดประธาน (eliminates...) จึงใช้ which"),
    ("Relative Clause (whose)", "The startup partnered with a logistics firm ___ automated drones deliver parcels in remote valleys.", ["where", "which", "whose", "that"], 2, "firm + ___ + automated drones แสดงความเป็นเจ้าของ จึงใช้ whose"),
    ("Relative Clause (when vs where)", "The museum curated an exhibition on the era ___ silent cinema gave way to talking pictures.", ["where", "which", "when", "whose"], 2, "era เป็นคำนามบอกเวลา จึงใช้ when"),
    ("Relative Clause (Prep + which)", "The council adopted a zoning ordinance ___ historic facades cannot be altered without special permits.", ["which", "under which", "whose", "who"], 1, "ประโยคหลังเป็น Passive สมบูรณ์แล้ว จึงใช้ under which"),
    ("Relative Clause (Preposition stranding)", "The diplomat raised an unresolved border issue ___ both ministries have argued over for decades.", ["over which", "where", "which", "in which"], 2, "มีบุพบท over ห้อยท้ายกริยา argued over อยู่แล้ว จึงใช้ which"),
    ("Relative Clause (of which)", "The foundation funded a wetland reserve, the ecological value ___ extends far beyond bird conservation.", ["which", "where", "of which", "whose"], 2, "โครงสร้างคือ the ecological value OF the reserve จึงใช้ of which"),
    ("Relative Clause (Prep + which)", "The prosecutor cited three sworn affidavits ___ eyewitnesses described the suspect fleeing the scene.", ["where", "in which", "which", "whose"], 1, "affidavits เป็นเอกสารคำให้การ และประโยคหลังสมบูรณ์แล้ว จึงใช้ in which"),
    ("Relative Clause (which - missing object)", "The gallery displayed the fragile tapestries ___ restorers had cleaned using specialized laser tools.", ["where", "in which", "which", "whose"], 2, "กริยา cleaned ขาดกรรมตรง (cleaned the tapestries) จึงใช้ which"),
    ("Relative Clause (where)", "The hikers sought shelter in a narrow canyon ___ fierce desert winds could not easily reach them.", ["which", "where", "whose", "whom"], 1, "ประโยคหลัง winds could not reach them สมบูรณ์แล้ว จึงใช้ where"),
    ("Relative Clause (which - missing subject)", "Engineers built a tidal turbine ___ harnesses ocean currents to generate clean electricity continuously.", ["where", "in which", "which", "when"], 2, "หลังช่องว่างขาดประธาน (harnesses...) จึงใช้ which"),
    ("Relative Clause (whose)", "The agency rescued several sea turtles ___ shells had been damaged by discarded fishing nets.", ["where", "which", "whose", "that"], 2, "sea turtles + ___ + shells แสดงความเป็นเจ้าของ จึงใช้ whose"),
]

# Build 150 more genuinely unique sentences across varied domains & grammar targets
domains = [
    # (noun_sing, noun_pl, verb_act_s, verb_act_base, obj_phrase, place_noun, place_clause, time_noun, time_clause, owner_noun, owner_prop, owner_clause, doc_noun, doc_clause, prep_verb, prep, pact_noun, pact_clause)
    ("a diagnostic sensor", "diagnostic sensors", "detects", "detect", "microscopic leaks in water pipelines", "a coastal wetland", "migratory cranes gather every winter", "the decade", "personal smartphones reshaped everyday communication", "an ancient glacier", "melting rate", "accelerated sharply over the past decade", "a detailed treaty", "both governments pledged to halve carbon emissions", "depended", "on", "a municipal charter", "local neighborhoods retain strict control over zoning"),
    ("a lightweight alloy", "lightweight alloys", "withstands", "withstand", "extreme heat inside jet turbines", "an alpine observatory", "atmospheric turbulence remains remarkably low", "the era", "steam locomotives revolutionized continental travel", "a regional airline", "debt burden", "forced the board to restructure operations", "a leaked report", "engineers warned of structural fatigue in the bridge", "relied", "on", "a bilateral accord", "customs duties on medical supplies were suspended"),
    ("a neural algorithm", "neural algorithms", "predicts", "predict", "seasonal crop yields from satellite data", "a volcanic crater", "geothermal steam escapes through narrow vents", "the moment", "the orbital telescope transmitted its first sharp image", "a fledgling startup", "flagship app", "gained two million users within a month", "a court ruling", "the judge struck down the controversial surveillance fee", "focused", "on", "a regulatory framework", "banks must hold higher emergency cash reserves"),
    ("a biodegradable polymer", "biodegradable polymers", "breaks down", "break down", "safely in coastal seawater within weeks", "a dense mangrove forest", "juvenile reef fish find shelter from predators", "the century", "printed books democratized scientific knowledge", "a historic cathedral", "ornate dome", "required decades of painstaking restoration", "a field journal", "the botanist cataloged dozens of medicinal orchids", "insisted", "on", "a maritime pact", "fishing fleets must limit seasonal catches"),
    ("a portable spectrometer", "portable spectrometers", "identifies", "identify", "trace contaminants in drinking water", "a remote desert basin", "solar panels operate at peak efficiency", "the afternoon", "the peace delegates signed the final armistice", "a coastal fishing town", "economy", "depends heavily on sustainable shellfish farming", "a royal decree", "the monarch abolished feudal grain taxes", "referred", "to", "a federal statute", "employers must disclose workplace safety violations"),
    ("a resilient crop strain", "resilient crop strains", "tolerates", "tolerate", "prolonged droughts and salty soils", "an underground cavern", "blind salamanders navigate using vibrations", "the period", "classical composers experimented with bold harmonies", "a biotech laboratory", "breakthrough vaccine", "passed its final clinical evaluation", "a quarterly bulletin", "economists lowered their growth forecasts", "commented", "on", "a regional directive", "factories must recycle industrial wastewater"),
    ("a high-speed rail link", "high-speed rail links", "connects", "connect", "major inland manufacturing hubs", "a sheltered harbor", "cargo vessels anchor safely during typhoons", "the winter", "record blizzards paralyzed northern transit networks", "a public library", "digital archive", "attracts researchers from around the world", "a signed affidavit", "the witness retracted his earlier statement", "voted", "for", "a safety protocol", "pilots undergo simulator checks twice yearly"),
    ("an autonomous buoy", "autonomous buoys", "measures", "measure", "deep-ocean acidity and current velocity", "a rocky archipelago", "seals breed undisturbed by commercial ships", "the spring", "volcanic ash disrupted transatlantic air routes", "a multinational bank", "reputation", "suffered after the compliance scandal", "a research paper", "physicists challenged the standard dark-matter model", "aimed", "for", "a zoning guideline", "developers must preserve historic street trees"),
    ("a solar desalination unit", "solar desalination units", "purifies", "purify", "brackish groundwater for arid communities", "a bustling night market", "street vendors serve traditional spiced noodles", "the night", "the observatory detected a rare supernova explosion", "a tech conglomerate", "stock price", "rebounded strongly following earnings", "a policy brief", "analysts recommended targeted transit subsidies", "fought", "for", "a trade covenant", "agricultural exports face zero import quotas"),
    ("a precision laser", "precision lasers", "carves", "carve", "microscopic circuits onto silicon wafers", "a tranquil botanical garden", "rare alpine ferns thrive inside glasshouses", "the autumn", "global supply chains began normalizing steadily", "a boutique hotel", "rooftop terrace", "overlooks the illuminated riverfront", "a travel diary", "the explorer mapped treacherous mountain passes", "cared", "about", "a conservation rule", "timber harvesting is banned near watersheds"),
]

participle_specs = [
    ("Participle Clause (V.ing vs V.3)", "___ to the strict privacy mandate, the software firm refused to hand over user logs.", ["Binding", "Bound", "To bind", "Have bound"], 1, "สำนวน Passive คือ be bound to (ถูกผูกมัดโดยข้อบังคับ) จึงใช้ Bound"),
    ("Participle Clause (V.ing vs V.3)", "___ by the sudden spike in energy prices, several steel mills paused night shifts.", ["Alarming", "Alarmed", "To alarm", "Were alarmed"], 1, "โรงงานเหล็ก 'รู้สึกตื่นตระหนก/ได้รับผลกระทบจาก' ราคาพลังงาน จึงใช้ Alarmed"),
    ("Participle Clause (V.ing vs V.3)", "___ the complex legal wording carefully, the mediator proposed a compromise clause.", ["Having reviewed", "Reviewed", "Being reviewed", "Have reviewed"], 0, "ผู้ไกล่เกลี่ยทบทวนข้อความเสร็จก่อนจะเสนอทางออก จึงใช้ Having reviewed"),
    ("Participle Clause (V.ing vs V.3)", "The committee launched a public portal, ___ citizens to track municipal spending in real time.", ["allowed", "allowing", "was allowing", "to allow"], 1, "หลังคอมมาไม่มีคำเชื่อม และมีกรรมตรง (citizens) จึงใช้ allowing"),
    ("Participle Clause (V.ing vs V.3)", "___ in a remote valley surrounded by peaks, the monastery remained untouched for centuries.", ["Situating", "Situated", "Having situated", "To situate"], 1, "อาราม 'ตั้งอยู่' (be situated in) ใช้รูป V.3 คือ Situated"),
    ("Participle Clause (V.ing vs V.