import os
# BOT VERSION: 2026-12-14-r43 — รอบ 35 (เรื่องเดียวจากเคสจริง 4 ธ.ค. 2569 09:54 น.: นายถามในกลุ่มว่า "มีนัดอากงวันไหนบ้าง" บอทที่เพิ่งย้ายไป service US และเส้นทาง AI เพิ่งกลับมาใช้ได้ ตอบเรียบเรียงว่า "นัดของอากง (นายธงไท)" แล้วยกนัด รพ. ของอานุกทั้งหมด (8 ธ.ค. คลินิกประสาท/อาชีวเวชกรรม, 9 ธ.ค. เคมีบำบัด, 15 ธ.ค. MRI Brain) ไปเป็นของอากง — ธงไทคือชื่อจริงของอานุก ส่วนอากงชื่อจริงคือเทียนชัย ต้นเหตุคือทาง QA ปกติส่งรายการอีเวนต์รวมทั้งบ้านให้ Gemini คัดแยกตามคนเอง รอบนี้ (1) ถ้าคำถามระบุตัวบุคคลคนเดียว โค้ดกรองอีเวนต์ด้วยชุดชื่อจับคู่ของรอบ 30 ก่อนส่ง AI เหลือเฉพาะของคนนั้น ไม่มีเลยตอบไม่พบจากโค้ด ห้ามหยิบของคนอื่นแทน (2) ล็อกตัวตนใน prompt: อากง=เทียนชัย ตั้งทอง, อานุก=ธงไท ตั้งทอง, อาหนุ่ย=ชัยพร ตั้งทอง + ห้ามย้ายนัดข้ามคน + ห้ามเดาชื่อจริงในวงเล็บเอง — คำถามไม่ระบุคนพฤติกรรมเดิมไม่เปลี่ยน)
# (ประวัติรอบ 34: 2026-12-04-r34 — รอบ 34 (เรื่องเดียวจากเคสต่อเนื่อง 3–4 ธ.ค. 2569: ตัว diagnostic รอบ 33 ที่ให้บอทบันทึกประเทศ IP ขาออกตอนสตาร์ต deploy ขึ้นจริง 4 ธ.ค. 08:37 แต่ตัวมันเองเช็กไม่สำเร็จ — log ออก 'lookup error (non-fatal): HTTP Error 403' เพราะ ip-api.com ตัวฟรีใช้ผ่าน HTTPS ไม่ได้ (HTTPS เป็นฟีเจอร์เสียเงิน; พิสูจน์ซ้ำจากเครื่อง Muse: https=403, http=ปกติ) รอบนี้จึงถาม 3 แหล่งเรียงลำดับ Cloudflare trace (HTTPS) → ip-api ผ่าน HTTP → ipapi.co จนกว่าจะได้ประเทศ; ยังเป็น diagnostic อย่างเดียว ไม่แตะพฤติกรรมบอท — คิวเดิมข้อ 2/4 ยังค้างไปรอบถัดไป))
# (ประวัติรอบ 33: 2026-12-04-r33 — รอบ 33 (เรื่องเดียวจากเคสจริง 3 ธ.ค. 2569: Gemini ตอบ 'User location is not supported for the API use' ทุกเส้นทาง AI หลัง deploy r32 ทั้งที่ redeploy เปลี่ยน instance แล้วก็ยังแดงชุดเดิม — ปัญหาอยู่ระดับภูมิภาค/IP ขาออกร่วมของ Render หรือฝั่ง key ไม่ใช่ instance รายตัว; รอบนี้แค่บันทึกประเทศของ IP ขาออกตอนสตาร์ตลง log (thread แยก ไม่ขวาง boot ของ gunicorn) เพื่อตัดเชือกก่อนเลือกทางแก้ ไม่แตะพฤติกรรมบอท — คิวเดิมข้อ 2/4 ยังค้างไปรอบถัดไป))
# (ประวัติรอบ 32: 2026-12-03-r32 — รอบ 32 (เรื่องเดียวจากเคสจริงเช้า 2–3 ธ.ค. 2569: ทักทายเช้าไม่มีทั้งอากาศและฝุ่น 2 เช้าติด ทั้งที่รอบ 25/28 แยกชั้นฝุ่นไว้แล้ว — เช็ก log Render ยืนยันต้นเหตุซ้อนกัน 3 ชั้น: Open-Meteo ตอบ 429 จาก IP ร่วมของ Render free, wttr.in ล่ม 500 พร้อมกัน และ deploy r31 ล้างแคชอากาศในหน่วยความจำพอดี ส่วนชั้นที่ทำให้ฝุ่นหายตามไปด้วยคือโครงสร้าง fetch_city_weather เอง ที่เรียก fetch_pm25_line เฉพาะกิ่งที่อากาศสำเร็จ ทั้งที่ฝุ่นมีแหล่งของตัวเองที่ไม่ได้ล่มตาม; รอบนี้ (1) fetch_json_url retry พร้อม backoff เมื่อเจอ 429/5xx สูงสุด 3 ครั้ง (2) แคชอากาศเขียนลง bot_state คู่กับหน่วยความจำ — deploy/รีสตาร์ตแล้วแคชยังอยู่ ทุกแหล่งล่มให้เสิร์ฟแคชของวันนี้ พร้อมป้ายเวลาข้อมูลแทนตัดส่วนอากาศทิ้ง (3) ดึงบรรทัดฝุ่นอิสระจากผลอากาศเสมอ อากาศล่มสนิทไม่มีแคชก็ยังโชว์บรรทัดฝุ่นได้ — คิวเดิมข้อ 2/4 ยังค้างไปรอบถัดไป))
# (ประวัติรอบ 31: 2026-12-02-r31 — รอบ 31 (เรื่องเดียวจากเคสจริงเช้า 2 ธ.ค. 2569: นายเทสต์ถามบอทแบบ 1:1 ว่า 'วันนี้มีนัดอะไรไหม' บอทเห็นเฉพาะปฏิทินครอบครัว ส่วนนัดงาน/นัดส่วนตัวของนายอยู่ในปฏิทินส่วนตัว (chaiwattosan@gmail.com) ที่บอทไม่เคยเห็น — นายสั่งให้บอทดูปฏิทินของนายด้วยเฉพาะตอนนายถามส่วนตัว ส่วนกลุ่มบ้านตั้งทองตอบเฉพาะปฏิทินบ้านตั้งทองตามเดิม; วิธีทำ: นายแชร์ปฏิทินส่วนตัวให้ service account ของบอทแบบ reader (อ่านอย่างเดียว) + ประตู qa_include_personal (ต้องเป็นแชต 1:1 จริงและผู้ถามเป็น ADMIN_USER_ID เท่านั้น) ส่งธง include_personal เข้า fetch_upcoming_events ให้ค้นสองปฏิทินรวมกันและติดป้าย [ปฏิทินส่วนตัว] ในคำตอบ — กลุ่ม/ห้อง/สมาชิกคนอื่น/ตัวเตือน/ทักทายเช้า/การสร้างนัด ไม่แตะเลย และถ้าดึงปฏิทินส่วนตัวพลาด (เช่นถูกถอนสิทธิ์แชร์) ให้ถอยไปตอบจากปฏิทินครอบครัวอย่างเดียว ห้ามล้มทั้งคำตอบ))
# (ประวัติรอบ 30: 2026-12-01-r30 — รอบ 30 (3 เรื่องจากเคสจริงเช้า 1 ธ.ค. 2569 วันที่นายพาอากงไปทำ Bone Scan ที่ รพ.มหาราช: (1) สรุปนัดรายคน — นายพิมพ์ "สรุปนัดอากง" ในแชต 1:1 บอทตีความเป็นโหมดสรุปนัดจากบทสนทนาตอบคนละเรื่อง และสรุปนัดหมอรวมของรอบ 26 กรองรายคนไม่ได้ → กิ่ง deterministic ใหม่ (detect_person_summary_request/answer_person_summary) วางก่อนทั้งสรุปนัดหมอและโหมดสรุปนัด จับชื่อจริง ธงไท/เทียนชัย ที่ตาราง alias เดิมไม่มี (2) ถอดกฎขอใบส่งตัวออกจาก family_rules — น้องนกยืนยันเคสอานุกไม่ต้องขอใบส่งตัวเลยสำหรับนัดรักษาต่อเนื่องที่ รพ.มหาราช (Cancer Anywhere) นายยกเลิกอีเวนต์ขอใบส่งตัวในปฏิทินแล้ว แต่กฎที่ seed ไว้ใน bot_state ตั้งแต่รอบ 29 ยังอยู่ จะสร้างงานผิดต่อไปเงียบ ๆ → migration จับคู่เป๊ะถอดเฉพาะกฎเดิมออก + ไม่ seed กฎใดเป็นค่าเริ่มต้นอีก (3) ด่านกันซ้ำมองไม่เห็นอีเวนต์ทั้งวัน — รูปใบนัด Bone Scan เป็นนัดเดียวกับอีเวนต์ทั้งวันที่มีอยู่ บอทเสนอร่างซ้ำโดยไม่มีคำเตือน (นายต้องพิมพ์ "ไม่เอา" เอง) → find_suspected_duplicate เช็กอีเวนต์ทั้งวันด้วย (ข้อ ง) และร่างใบนัดจากรูปแนบบรรทัดเตือนนัดวันเดียวกัน — รายละเอียดเคสของแต่ละข้ออยู่ในคอมเมนต์ประจำส่วนของโค้ด))
# (ประวัติรอบ 29: 2026-11-27-r29 — รอบ 29 (6 เรื่องจากเทสต์สดใบนัดของอานุกเช้า 27 พ.ย. 2569: (A) โฟลว์รอเวลาใบนัดโดน QA ตารางนัดแย่งตอบเพราะคำว่า "ตัดไหม" มีคำใบ้ "ไหม" ปนอยู่กลางคำ + คำตอบเต็มประโยคที่มีวันใหม่ไม่เคยลงนัดได้เลย → เช็กสถานะรอเวลาก่อนประตู QA, คำใบ้ "ไหม" นับเฉพาะท้ายประโยค, คำตอบแกะวัน+เวลาแบบเต็มประโยคได้ (B) ส่งรูปหลายใบของนัดเดียวกันไม่เปิดโฟลว์แข่งกัน/ไม่สร้างร่างซ้ำ — รวมเข้ากับเคสที่ค้างอยู่แทน (C) ถอด "ขั้นตอน" จากใบขั้นตอนบริการและช่องติ๊กบนใบนัดเป็นรายการมีโครงสร้าง ลงทั้งร่างและ description ของนัด (D) ร่างใบนัดที่รออยู่แก้ด้วยข้อความอย่าง "ผู้ป่วย ..." ได้เลย ไม่ต้องเริ่มใหม่ (E) กฎยืนพื้นใน bot_state (นัดมหาราชต้องขอใบส่งตัวล่วงหน้า 7 วัน) สร้างงานล่วงหน้าให้เอง + เช็กลิสต์ถามขั้นตอนพิเศษ/เงื่อนไขผูกนัดอื่นหลังยืนยันนัด + ตัวเตือนและสรุปเช้าดึงรายละเอียดใน description ขึ้นมาโชว์ (F) ชั้นเตือน 1440 ของนัด รพ. ข้ามได้เมื่อสรุปเช้าเล่าไปแล้ว ยกเว้นนัดที่มีการเตรียมตัวล่วงหน้า — นายเคาะ 27 พ.ย. แทนกฎ "ห้ามข้ามเด็ดขาด" เดิม — รายละเอียดเคสของแต่ละข้ออยู่ในคอมเมนต์ประจำส่วนของโค้ด))
# (ประวัติรอบ 28: 2026-11-23-r28 — รอบ 28 (เรื่องเดียวจากเคสจริงเช้า 23 พ.ย. 2569: ทักทายเช้ากลุ่มไม่มีบรรทัดฝุ่นทั้งสองเมืองอีก ทั้งที่รอบ 25 แยก fetch ฝุ่น + แคช bot_state 36 ชม. ไว้แล้ว — host ฝุ่นของ Open-Meteo พลาดต่อเนื่องหลายวันจาก IP ร่วมของ Render จนแคชหมดอายุ โครงสร้างยังเป็น "แหล่งเดียว" อยู่ดี; รอบนี้เติม Air4Thai (สถานีวัดกรมควบคุมมลพิษ คนละโครงสร้างพื้นฐาน ตามบทเรียนแหล่งสำรองแบบ wttr.in ของฝั่งอากาศ) เป็นแหล่งสดชั้นสุดท้ายก่อนถอยไปแคช ใน fetch_pm25_line: ค่าสถานีเป็นค่าปัจจุบันของสถานีใกล้สุด ไม่ใช่สูงสุดของวัน จึงใช้ฟอร์แมตติดป้ายชื่อสถานี+เวลาวัดแยกต่างหาก และไม่เขียนลงแคช pm25 (แคชนั้นเก็บเฉพาะค่าสูงสุดรายวัน); นายเคาะให้เช้าหน้าหนาว/หน้าฝุ่น คนในบ้านจะตามดูและถามเรื่องฝุ่นกัน — สูตรเดียวกับที่ลงบอท Telegram เช้าเดียวกัน; คิวเดิมข้อ 1/2/4 ยังค้างไปรอบถัดไปเหมือนเดิม — ดู _fetch_pm25_air4thai))
# BOT VERSION: 2026-11-22-r27 — รอบ 27 (ชุดแรก — ฟีดแบ็กนายเช้า 22 พ.ย. 2569 จากการเทียบบอท LINE กับ Telegram ในเช้าวันเดียวกัน; คิวข้อ 1/2/4 เดิมยังค้างไปรอบถัดไป): (1) ทักทายเช้าเรียงแบบ Telegram ที่นายชอบ: หัวข้อเรื่องนัดขึ้นก่อน อากาศไว้ท้ายสุด และอากาศเฉพาะวันนี้ — ตัดบรรทัดย่อพยากรณ์พรุ่งนี้/มะรืนนี้ออกจากทักทาย (ของเดิมรอบ 23 ข้อ 4(ก)) เพราะนายบอกว่ารก อยากรู้ให้ถามอากาศเป็นช่วงเอาเอง (คิวเดิมข้อ 5) (2) วันไม่มีนัดให้ทักทายบอกชัด ๆ ว่า "วันนี้ไม่มีนัดหมายครับ" แบบบอท Telegram (คิวเดิมข้อ 3 — เคสจริง 21-22 พ.ย.: LINE เงียบหายทั้งหัวข้อจนแยกไม่ออกว่าไม่มีนัดหรือบอทพัง) โดยมีธง ok จาก _today_schedule_entries ค้ำ: บอกได้เฉพาะเมื่ออ่านปฏิทินสำเร็จจริง อ่านพลาดห้ามพูดว่าไม่มีนัด (3) พิมพ์ "ผลบอล" ตอบผลการแข่งตรง ๆ และ "โปรแกรมบอล" ตอบโปรแกรมแข่งตรง ๆ ไม่ต้องอ้อมเปิดเมนูการ์ดก่อน (เคสจริง 22 พ.ย.: นายพิมพ์ ผลบอล ในแชต 1:1 แล้วบอทเงียบ เพราะคำนี้ไม่ใช่ทั้งคำเรียกเมนูและป้ายปุ่ม) (4) ถาม "ลอยกระทงวันไหน" ตอบได้ตรง ๆ (เคสจริง 21 พ.ย. เย็น: ต้องถามอ้อมว่า "วันพระถัดไปวันไหน" ถึงได้คำตอบ ทั้งที่อีเวนต์ในปฏิทินตั้งชื่อ "วันพระ (วันลอยกระทง)" ไว้อยู่แล้ว) — ดู answer_loy_krathong บนฐานรอบ 26
# (ประวัติรอบ 26: 2026-11-14-r26 — รอบ 26: 6 เรื่องจากเคสจริง 11–14 พ.ย. 2569 บนฐานรอบ 25: (1) สถานะ "ยิงแล้ว" ของตัวเตือนเก็บลง bot_state — เคส 11 พ.ย. 2569 deploy r25 ตอน 11:08 ทับหน้าต่างตามเก็บ 12 ชม. ของเตือนล่วงหน้า 1 วันนัด รพ. พอดี เตือนที่ยิงไปแล้วจึงยิงซ้ำ เพราะ notified จำในหน่วยความจำอย่างเดียว รีสตาร์ตแล้วลืมหมด (บทเรียนเดียวกับธงทักทายเช้ารอบ 20) (2) เตือน 30 นาทีของนัด รพ. ที่ใช้แพตเทิร์นมาตรฐาน [1440, 30] ข้ามได้เมื่อนัดอยู่ใน list ทักทายเช้าวันนั้น — เคส 12 พ.ย. 2569 อาหนุ่ยส่งอากงตั้งแต่ ~07:00 น. เจาะเลือดเสร็จ 07:27 น. แต่เตือน 30 นาทียังยิงตอน 09:00 น. ไม่มีผลอะไรแล้ว (ชั้น 1440 ของนัด รพ. ยังห้ามข้ามเด็ดขาด และวันไหนไม่มีทักทายเช้า ชั้น 30 นาทีต้องยังยิงเป็นตาข่ายสำรอง) (3) ร่างยืนยันการยกเลิกนัด — เดิมไฟล์นี้ไม่มีโค้ดลบอีเวนต์เลยสักบรรทัด โฟลว์เลื่อนนัดรอบ 23 เลื่อนได้อย่างเดียว: รอบนี้พิมพ์ ไม่ไป/ไม่ได้ไป/ยกเลิกนัด แล้วจับคู่ได้นัดเดียวชัดใน 7 วัน → โพสต์ร่าง ลบจริงเมื่อมีคนพิมพ์ "ตกลง" เท่านั้น ห้ามลบเงียบ (ต้นเหตุ: นัดติ่มซำ ส. 14 พ.ย. ที่บอทสร้างจากคำชวนของอาหนุ่ยเมื่อ 12 พ.ย. — ถ้าใครเปลี่ยนใจไม่ไป จะไม่มีทางยกเลิกผ่านบอทเลย) (4) ใบนัดจากรูปที่ถอดได้แต่ไม่มีเวลา → บอทถามเวลากลับแทนที่จะปล่อยนัดเงียบ/ค้างค่าตั้งต้น — เคสออดิตนัดอากง 12 พ.ย. 2569: นัดห้องตรวจนิวเคลียร์ อ. 1 ธ.ค. 2569 ไม่มีเวลา นัดไม่ลงปฏิทินและไม่มีใครรู้ว่าหาย (สถานะ "รอเวลา" เก็บลง bot_state หมดอายุ 30 นาที สมาชิกตอบเป็นเวลาล้วน ๆ เช่น "08.30" บอทสร้างนัดต่อทันทีผ่านเส้นทางใบนัดเดิม) (5) คำสั่ง "สรุปนัดหาหมอทั้งหมด" แบบ deterministic — เดิมถาม-ตอบตารางมีกรอบปริยาย 14 วัน ถามรวดเดียวข้ามเดือนไม่ได้ (ออดิต 12 พ.ย. ชุดเดียวกัน: Muse ต้องเทียบปฏิทินเองถึงเห็นว่านัดอากงหาย 2 นัด) รอบนี้กิ่งใหม่กรองเฉพาะนัดการแพทย์ล่วงหน้า 180 วันด้วยตัวจำแนก is_hospital_appointment ชุดเดียวกับตัวเตือน ตอบเป็นรายการเรียงเวลา โค้ดล้วนไม่ผ่าน AI (6) เติมคำใบ้ "อาทิตย์หน้า"/"อาทิตย์ถัดไป" ในตัวตรวจคำถามอากาศแบบช่วงวัน — เคส 14 พ.ย. 2569 อานุกถาม "@Bot ดูสภาพอากาศอาทิตย์หน้าให้หน่อยว่าที่บ้านเชียงใหม่ จะมีฝนไหม" ไม่ชนคำใบ้เดิม ('ช่วง','สัปดาห์','อาทิตย์นี้',...) สักคำ บอทเลยตอบเฉพาะวันนี้ทั้งที่ฟังก์ชันตอบรายวัน 7 วันมีมาตั้งแต่รอบ 23 ข้อ 4(ข) อานุกบ่นในกลุ่มว่าถามอาทิตย์หน้าไม่ใช่วันนี้)
# (ประวัติรอบ 25: 2026-11-11-r25 — รอบ 25: 2 เรื่องจากเคสจริงเช้า 11 พ.ย. 2569 บนฐานรอบ 24: (1) แยกการดึงฝุ่น PM2.5 ออกจากการดึงอากาศ + แคชค่าฝุ่นลง bot_state — เคสทักทายเช้า 11 พ.ย. 06:44 น. Open-Meteo ตอบ 429 รัว ๆ (โควตาต่อ IP ของ datacenter ร่วมเต็ม บทเรียนเดิมตั้งแต่รอบ 12) โค้ดเดิมดึงอากาศกับฝุ่นชุดเดียวกันใน _weather_from_open_meteo พอ forecast ล่มทั้งฟังก์ชันคืน None แล้วถอยไป wttr.in ซึ่งไม่มีข้อมูลฝุ่น บรรทัดฝุ่นจึงหายจากทักทายทั้งที่ตัวเลขอุณหภูมิยังอยู่ รอบนี้แยก fetch_pm25_line เป็นอิสระ (คนละ host คนละ try) ต่อบรรทัดฝุ่นเข้ากับอากาศจากแหล่งไหนก็ได้ที่สำเร็จ และแคชค่าฝุ่นล่าสุดลงชีต bot_state แยกตามเมือง — ดึงสดไม่ได้ให้ใช้แคชอายุไม่เกิน 36 ชม. พร้อมป้าย "(ค่าล่าสุดเมื่อ ...)" เก่ากว่านั้นไม่แสดง (2) ด่านกันนัดซ้ำแบบร่างยืนยัน — เคสเช้าเดียวกัน: บอทยิงเตือนล่วงหน้า 1 วันของนัดเดิม "พาอากงไปนัดหมายทางการแพทย์" 12 พ.ย. 09:30 (ในนัดเดิมมีออกบ้าน 07:00 จดอยู่แล้ว) อาหนุ่ยถามอากงในกลุ่มว่า "พรุ่งนี้ล้อหมุน 7.00 น. แม่นก่อครับ" อากงตอบยืนยัน "ล้อหมุน 07.00 12 พย 69 เจาะเลือดครับ" ตัวแยกนัดมองเป็นนัดใหม่ บอทสร้างอีเวนต์ "ล้อหมุนไปเจาะเลือด" 07:00 ซ้ำกับนัดเดิม และยิงเตือนล่วงหน้า 1 วันของอีเวนต์ใหม่เข้ากลุ่มทันที (เผาโควตา push กลุ่ม — เดือนนี้ใช้ไปแล้ว 154/300) ผู้ดูแลลบอีเวนต์ซ้ำออกแล้ว รอบนี้ก่อนสร้างนัดจริงมีด่าน deterministic เช็กอีเวนต์วันเดียวกัน (เวลาออกบ้านตรง/เวลาทับซ้อน/สตริงร่วม ≥4 ตัวอักษร) ถ้าน่าสงสัยว่าซ้ำให้โพสต์ร่างถามก่อนด้วย reply: พิมพ์ "ใช่" = นัดเดียวกัน ไม่สร้างซ้ำ / พิมพ์ "แยก" = คนละนัด สร้างเลย ร่างเก็บใน bot_state หมดอายุ 24 ชม. ตามแพตเทิร์นร่างเลื่อนนัดรอบ 23)
# (ประวัติรอบ 24: 2026-11-10-r24 — แพตช์เล็กข้อเดียว: คำตอบ "อยู่บ้าน" ปิดโฟลว์คำถามออกบ้านไม่เงียบ (เคสอากงตอบ "ดูทีวีที่บ้าน" 10 พ.ย.) + นัดถ่ายทอดสดไม่ถามออกบ้านตั้งแต่ต้น บนฐานรอบ 23 (8 เรื่อง: เวลาแบบไทยในข้อความยืนยันนัด / นัดคนนอกเข้ามาบ้านไม่ถามออกบ้าน / ข้ามเตือน 1 วันที่ทักทายเล่าไปแล้ว / ชุดหน้าหนาว+≈AQI / กันคำขอบใจสลับฝั่ง / โหมดนัดส่วนตัว / ตรวจจับเลื่อนนัดแบบร่างยืนยัน / push แรกของวันอัปเกรดเป็นทักทายเต็ม) — รายละเอียดเคสของแต่ละเรื่องอยู่ในคอมเมนต์ประจำส่วนของโค้ด)
# (ประวัติรอบ 22: 2026-11-06-r22 — รอบ 22 (ลดความรกของกลุ่มในวันงานซ้อน — ฟีดแบ็กอานุก + เคสจริงเช้า 6 พ.ย. 2569: ทักทาย 09:15 list งานครบแล้ว เตือน 30 นาทีของช่างอลูมิเนียมยังยิงซ้ำ 09:30; นายเคาะกรอบ: (1) ถ้าวันนี้ทักทาย + list ทั้งวันไปแล้ว ให้ข้ามเตือนล่วงหน้า 30 นาทีของรายการที่อยู่ใน list — เฉพาะเตือนธรรมดา [30] ของงานทั่วไปเท่านั้น ยกเว้นนัดหาหมอ/ใบนัด (ตัว 30 นาทีคือตัวกำหนดเวลาออกบ้าน) และนัดที่สมาชิกสั่งเตือนไว้ชัดหลายชั้น (2) ถ้าเช้านั้นไม่มีใครทักเลย พอถึงเวลาเตือนแรกของวันให้ "อัปเกรด" push นั้นเป็นทักทาย + list ทั้งวันแทน (push เดียว โควตาเท่าเดิม ไม่เพิ่ม push ทักทายแยก) (3) รายการที่ list ไปแล้วเก็บเป็น event ID ลงชีต bot_state ให้ตัวเตือนเช็กตรงตัว — ดู today_schedule_entries / claim_greeting_state / send_greeting_push และบล็อก "รอบ 22" ใน background_calendar_reminder_worker))
# (ประวัติรอบ 21: 2026-11-06-r21 — รอบ 21 (2 เรื่องจากเคสจริงเช้า 6 พ.ย. 2569: (1) "ล้อหมุน" — อาหนุ่ยพิมพ์บอกเวลาออกบ้านมาในข้อความสั่งนัดเดียวกันแล้ว ("ล้อหมุน 9.50 น.") แต่บอทยังถาม "ออกบ้านกี่โมง" ซ้ำจนไม่มีใครตอบ เพราะตัวถามไม่รู้ว่าเวลาเริ่มนัดมาจากคำว่าล้อหมุน; รอบนี้ตรวจคำว่า ล้อหมุน/ออกบ้าน + เวลา ในข้อความต้นทางแบบ deterministic ถ้าเจอให้จดเวลาออกบ้านลงนัดเลย ไม่ถามซ้ำ — ดู extract_stated_departure (2) "ร่างนัดรอบถัดไปจากรายงาน" — อาหนุ่ยรายงานฉีดปลวกเสร็จ + "อีก 4 เดือนมาใส่ซ้ำรอบ 2" โดยไม่ได้สั่งบอท ข้อมูลรอบถัดไปเกือบหายไปกับบทสนทนา; รอบนี้ถ้าข้อความคุยทั่วไปมีสัญญาณ "งานซ้ำ + ระยะห่างรอบ" และวันนี้มีอีเวนต์บริการที่จบไปแล้วให้จับคู่ บอทจะเสนอร่างนัดรอบถัดไปให้สมาชิกพิมพ์ "ลงนัด" ยืนยันก่อนเสมอ ไม่ลงเองเงียบ ๆ — ร่างเก็บในชีต bot_state (รอดข้ามรีสตาร์ต) หมดอายุเที่ยงคืน — ดู handle_followup_report)
# (ประวัติรอบ 20: 2026-11-06-r20 — รอบ 20 (เก็บธง "ทักทายเช้าแล้ว" ลง Google Sheet ให้รอดข้ามการรีสตาร์ต: เคสจริงเช้า 6 พ.ย. 2569 ทักทายออก 2 รอบในวันเดียว — รอบแรก 07:25 จากการทดสอบหลัง deploy r18, รอบสอง 09:15 ตอนสมาชิกส่งข้อความแรกหลังมีการ deploy r19 ตอน 07:55 เพราะธงเดิมเป็นตัวแปรในหน่วยความจำ รีสตาร์ตแล้วหายหมด; รอบนี้เช็ก/จองสิทธิ์ในชีต "bot_state" ของสเปรดชีตเล่มเดิมก่อนทัก อ่าน/เขียนชีตไม่ได้ให้ถอยไปใช้ธงหน่วยความจำแบบรอบ 18 — ดู read_persisted_greeting / write_persisted_greeting และ maybe_morning_greeting)
# (ประวัติรอบ 19: 2026-11-06-r19 — รอบ 19 (ชิมลาง "ยิงเตือนตรงหาคนที่รับผิดชอบ" เพื่อประหยัดโควตา push: ตัวเลขจริงจาก OA Manager 6 พ.ย. 2569 ใช้ push ไป 70/300 ใน 5 วันแรกทั้งที่ยิงจริงแค่ ~7 ครั้ง เพราะ LINE นับ push เข้ากลุ่มตามจำนวนคนรับ (กลุ่ม 11 คนรวมบอท = คนรับ 10 → ครั้งละ 10 โควตา) เปิดไฟอย่างเดียว 30 วัน = 300 = โควตาทั้งเดือน; รอบนี้เฉพาะอีเวนต์ "เปิดไฟ" (งานประจำของอากง) จะยิงตรงหาผู้รับผิดชอบจาก env LIGHT_REMINDER_USER_ID (นับ 1/ครั้ง) ยิงตรงไม่ผ่านให้ถอยไปยิงกลุ่มตามเดิมในรอบเดียวกัน ส่วนเรื่องรวมของทั้งบ้านยังยิงเข้ากลุ่มเหมือนเดิม — ดู DIRECT_REMINDER_ROUTES ท้ายไฟล์ส่วนตัวเตือน)
import re
import json
import time
import hashlib
import unicodedata
import base64
import urllib.request
import urllib.parse
from datetime import datetime, timedelta
import pytz
import threading
from flask import Flask, request, abort

from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError, LineBotApiError
from linebot.models import MessageEvent, TextMessage, TextSendMessage, ImageMessage, StickerMessage
from linebot.models import PostbackEvent, FlexSendMessage, BubbleContainer, BoxComponent, TextComponent, ButtonComponent, PostbackAction, SeparatorComponent

import gspread
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

from google import genai
from google.genai import types

app = Flask(__name__)

LINE_CHANNEL_ACCESS_TOKEN = os.environ.get('LINE_CHANNEL_ACCESS_TOKEN')
LINE_CHANNEL_SECRET = os.environ.get('LINE_CHANNEL_SECRET')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
FAMILY_GROUP_ID = os.environ.get('FAMILY_GROUP_ID')
FAMILY_CALENDAR_ID = os.environ.get('FAMILY_CALENDAR_ID', 'primary')

# รอบ 31: ปฏิทินส่วนตัวของนาย (chaiwattosan@gmail.com) — บอทอ่านได้เพราะนายแชร์
# ให้ service account ของบอทแบบ reader (อ่านอย่างเดียว เขียน/ลบไม่ได้) เมื่อ
# 2 ธ.ค. 2569 ใช้เฉพาะเส้นทางถาม-ตอบตารางนัดที่ผ่านประตู qa_include_personal
# (แชต 1:1 ของนายคนเดียว) เท่านั้น — ห้ามใช้กับกลุ่ม/ห้อง/สมาชิกคนอื่น/ตัวเตือน/
# ทักทายเช้า/การสร้างนัดเด็ดขาด นัดส่วนตัวของนายต้องไม่รั่วเข้ากลุ่มครอบครัว
PERSONAL_CALENDAR_ID = os.environ.get('PERSONAL_CALENDAR_ID', 'chaiwattosan@gmail.com')

# ลิงก์เว็บแอปครัว (Apps Script) — ค่าเริ่มต้นเป็น /dev สำหรับทดสอบเอง
# พอ deploy เป็น /exec แล้ว ให้ตั้ง env KITCHEN_APP_URL ทับได้เลย ไม่ต้องแก้โค้ด
KITCHEN_APP_URL = os.environ.get('KITCHEN_APP_URL', 'https://script.google.com/macros/s/AKfycbyRe-pHPpJ_5q9tPDPyJJ3ZyVY-qycfRsdNcPR4dw/dev')
KITCHEN_KEYWORDS = {'ครัว', 'เปิดครัว', 'สต็อก', 'สต๊อก', 'stock', 'เมนู', 'สูตร', 'สูตรอาหาร', 'รายการซื้อ', 'สุขภาพ'}

# กำหนด User ID ส่วนตัวของคุณ Chaiwat สำหรับส่งรายงานแจ้งเตือนแอดมินโดยตรง
ADMIN_USER_ID = "U4408dd0ab71b56db6074273eb28651b0"

# [Train] ใช้ push_message ซึ่งนับเข้าโควตา LINE แผนฟรี (200 ข้อความ/เดือน) ทุกข้อความ
# เคยเผาโควตาหมดกลางเดือน (429 "You have reached your monthly limit" 23 ต.ค. 2026) จนตัวเตือนนัด (push เช่นกัน) ยิงไม่ได้
# ค่าเริ่มต้น = ปิด (log ยังลง Google Sheets ครบเหมือนเดิม) — เปิดเฉพาะตอนเทรน/ดีบักด้วย env TRAIN_PUSH_ENABLED=1 บน Render
TRAIN_PUSH_ENABLED = os.environ.get('TRAIN_PUSH_ENABLED', '0') == '1'

line_bot_api = LineBotApi(LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(LINE_CHANNEL_SECRET)

# ===== (เก็บกวาดรอบ 9, 31 ต.ค. 2569) โค้ดช่องสำรอง "Bot B" ถูกลบออกทั้งหมดแล้ว =====
# ที่มาเดิม: ต.ค. 2569 โควตา push ของ Bot A หมดกลางเดือน เลยเคยสร้าง Bot B เป็นอีก Official Account ไว้ push แทนตอน A เจอ 429
# แต่ข้อเท็จจริงที่ยืนยันจากเอกสาร LINE + เคสจริง 24 ต.ค. 2569: กลุ่มแชท 1 กลุ่มมี Official Account ได้ทีละ 1 ตัวเท่านั้น
# B จึงเข้ากลุ่มเดียวกับ A ไม่ได้เลย (ค้าง Pending ตลอด) — failover ข้าม OA ในกลุ่มเดียวกันทำไม่ได้โดยโครงสร้าง
# นายลบ Bot B ทิ้งทั้งหมดตั้งแต่ 24 ต.ค. ระบบเหลือ A ช่องเดียว โค้ดที่เหลืออยู่ (ตัวอ่าน env ของ B, ตัวส่ง failover,
# webhook ของ B) เป็น dead code ที่ไม่มีวันถูกเรียก จึงเก็บกวาดออกในรอบนี้ เหลือแต่คอมเมนต์นี้ไว้เล่าที่มา

if GEMINI_API_KEY:
    gemini_client = genai.Client(api_key=GEMINI_API_KEY)
else:
    gemini_client = None

# ชื่อโมเดล Gemini — เปลี่ยนรุ่นครั้งต่อไปแก้บรรทัดนี้บรรทัดเดียว (free tier: 3.5-flash-lite = 500 ครั้ง/วัน)
GEMINI_MODEL = 'gemini-3.5-flash-lite'

# รอบ 36 (diagnostic): ค่าคงที่เวอร์ชัน + print ตอน boot — เคส 4 ธ.ค. 2569: โค้ด
# r35 ตรวจในเครื่องถูกทุกขั้นและไฟล์ใน GitHub ก็ครบ แต่ instance ที่รันจริงยังตอบ
# พฤติกรรมของ build เก่า โดยไม่มีหลักฐานอะไรใน log ให้แยกได้ว่า "โค้ดที่รันอยู่"
# คือไฟล์ไหน รอบนี้จึงให้บอทประกาศเวอร์ชันตัวเองทุกครั้งที่สตาร์ต ใครเปิด log
# จะเห็นทันทีว่าตัวที่รับงานอยู่เป็น build ไหน ไม่ต้องเดาจากเวลา deploy อีก
BOT_VERSION = '2026-12-29-r52'
print(f"[boot] family-line-bot version={BOT_VERSION}")

# ===== รอบ 34: บันทึกประเทศของ IP ขาออกตอนสตาร์ต — ถาม 3 แหล่ง (diagnostic อย่างเดียว) =====
# ต่อจากรอบ 33 (เคส Gemini 'User location is not supported' 3 ธ.ค. 2569 — ต้องรู้ก่อนว่า
# Google เห็น IP ขาออกของบอทเป็นประเทศอะไร) รอบ 33 deploy ขึ้นจริง 4 ธ.ค. 08:37 น.
# แต่ตัว diagnostic เองกลับเช็กไม่สำเร็จ: log ออกมาเป็น '[r33-egress] lookup error
# (non-fatal): HTTP Error 403: Forbidden' — สาเหตุคือ ip-api.com ตัวฟรีเปิดให้ใช้ผ่าน
# HTTP อย่างเดียว ส่วน HTTPS เป็นฟีเจอร์เสียเงิน ยิง https ไปจึงได้ 403 (พิสูจน์ซ้ำจาก
# เครื่อง Muse ในวันเดียวกัน: https ได้ 403, http ได้ผลปกติ) บทเรียน: บริการฟรีแต่ละเจ้า
# มีเงื่อนไขซ่อนอยู่คนละแบบ อย่าผูก diagnostic ไว้กับแหล่งเดียว
# รอบนี้จึงถาม 3 แหล่งเรียงตามลำดับจนกว่าจะได้คำตอบ: (1) Cloudflare trace (HTTPS ฟรี
# ไม่ต้องมี key ตอบเป็น text บรรทัด ip=/loc=) (2) ip-api.com ผ่าน HTTP (3) ipapi.co
# (HTTPS ฟรีแบบจำกัด) ได้คำตอบจากแหล่งไหนให้ log แหล่งนั้นแล้วหยุด — print ลง log
# Render เท่านั้นเหมือนเดิม: ไม่แตะพฤติกรรมบอท ไม่เก็บอะไรลง state (IP ที่ได้คือ IP ร่วม
# ของ Render ไม่ใช่ข้อมูลส่วนบุคคลของสมาชิกบ้าน) ถ้าล่มทุกแหล่งให้เงียบ ห้ามล้มสตาร์ต
def _fetch_text(url, timeout=5):
    req = urllib.request.Request(url, headers={'User-Agent': 'family-line-bot'})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode('utf-8', 'replace')


def log_egress_ip_country():
    # แหล่ง 1: Cloudflare trace — HTTPS ฟรี ไม่ต้องมี key ตอบ text บรรทัด ip= / loc=
    try:
        text = _fetch_text('https://www.cloudflare.com/cdn-cgi/trace')
        kv = dict(line.split('=', 1) for line in text.strip().splitlines() if '=' in line)
        if kv.get('ip') and kv.get('loc'):
            print(f"[r34-egress] source=cloudflare IP={kv['ip']} country={kv['loc']}")
            return
        print(f"[r34-egress] cloudflare trace ตอบไม่ครบ: {kv}")
    except Exception as e:
        print(f"[r34-egress] cloudflare trace error: {e}")
    # แหล่ง 2: ip-api.com — ต้องเป็น HTTP เท่านั้น (ตัวฟรีกับ HTTPS = 403 บทเรียนรอบ 33)
    try:
        data = json.loads(_fetch_text(
            'http://ip-api.com/json/?fields=status,countryCode,country,query'))
        if data.get('status') == 'success':
            print(f"[r34-egress] source=ip-api IP={data.get('query')} country={data.get('countryCode')} ({data.get('country')})")
            return
        print(f"[r34-egress] ip-api lookup failed: {data}")
    except Exception as e:
        print(f"[r34-egress] ip-api error: {e}")
    # แหล่ง 3: ipapi.co — HTTPS ฟรีแบบจำกัดอัตรา เป็นแหล่งสุดท้าย
    try:
        data = json.loads(_fetch_text('https://ipapi.co/json/'))
        if data.get('country_code'):
            print(f"[r34-egress] source=ipapi IP={data.get('ip')} country={data.get('country_code')} ({data.get('country_name')})")
            return
        print(f"[r34-egress] ipapi lookup failed: {data}")
    except Exception as e:
        print(f"[r34-egress] lookup error (non-fatal): {e}")

# เรียกครั้งเดียวตอนสตาร์ตใน thread แยก — Procfile ใช้ gunicorn (main:app) บล็อก
# if __name__ == '__main__' ตอนท้ายไฟล์จึงไม่เคยรันบน Render ต้องเรียกตรงนี้เท่านั้น
# thread แบบ daemon ไม่ขวาง boot และไม่ขวางการปิด worker แต่อย่างใด
threading.Thread(target=log_egress_ip_country, daemon=True).start()

SCOPES = [
    'https://www.googleapis.com/auth/spreadsheets',
    'https://www.googleapis.com/auth/calendar'
]

def get_google_creds():
    creds_json = os.environ.get('GOOGLE_CREDENTIALS_JSON')
    if creds_json:
        creds_dict = json.loads(creds_json)
        return Credentials.from_service_account_info(creds_dict, scopes=SCOPES)
    return None

def get_sheet():
    creds = get_google_creds()
    client = gspread.authorize(creds)
    sheet_id = os.environ.get('GOOGLE_SHEET_ID')
    return client.open_by_key(sheet_id).worksheet("log")

# ===== รอบ 20: เก็บธง "ทักทายเช้าแล้ว" ลง Google Sheet (ที่เก็บถาวร รอดข้ามรีสตาร์ต) =====
# เคสจริงเช้า 6 พ.ย. 2569: ทักทายออก 2 รอบในวันเดียว — รอบแรก 07:25 (นายทดสอบหลัง deploy r18)
# รอบสอง 09:15 ตอนแม่หน่อยส่งเมนูอาหาร ทั้งที่ข้อความของแม่หน่อย 2 อันติดกันห่าง 1 วินาทีไม่ได้ทำซ้ำ
# (ล็อกจองสิทธิ์ของรอบ 18 ทำงานถูก) ต้นเหตุคือระหว่างนั้น deploy r19 ตอน 07:55 service รีสตาร์ต
# ธง MORNING_GREETED เป็น dict ในหน่วยความจำจึงหายหมด บอทเข้าใจว่าวันนี้ยังไม่ได้ทัก
# บทเรียน: สถานะที่ต้องจำข้ามการรีสตาร์ต ห้ามเก็บในหน่วยความจำอย่างเดียว
# วิธีเก็บ: ใช้สเปรดชีตเล่มเดียวกับที่บอทใช้อยู่แล้ว (GOOGLE_SHEET_ID) เพิ่มชีตชื่อ "bot_state"
# เก็บคู่ key/value — key = "morning_greeted:<group_id>", value = วันที่ล่าสุดที่ทัก (YYYY-MM-DD)
# ไม่มีชีตให้สร้างเองตอนใช้ครั้งแรก ไม่ต้องตั้ง env เพิ่ม ไม่ต้องขอสิทธิ์ใหม่ (scope spreadsheets
# อยู่ใน SCOPES ตั้งแต่เดิม) ส่วนการจองสิทธิ์ยังทำใต้ล็อกตัวเดิมและจอง "ก่อน" ดึงอากาศเหมือนรอบ 18
# แค่ขยายขอบเขตจากในโปรเซสเดียวเป็นข้ามโปรเซส/ข้ามการ deploy
# โหมดเสื่อม: อ่าน/เขียนชีตพลาด (เน็ตหลุด ฯลฯ) ให้ถอยไปใช้ธงหน่วยความจำอย่างเดียวแบบรอบ 18
# พร้อมพิมพ์เตือนใน log — ยอมรับความเสี่ยงซ้ำเฉพาะกรณีชีตล่มพร้อมกับรีสตาร์ตในเช้าเดียวกัน
# ดีกว่าบล็อกการทักทายทั้งเช้าเพราะที่เก็บสถานะล่ม

STATE_WORKSHEET_NAME = "bot_state"

def get_state_worksheet():
    creds = get_google_creds()
    client = gspread.authorize(creds)
    spreadsheet = client.open_by_key(os.environ.get('GOOGLE_SHEET_ID'))
    try:
        return spreadsheet.worksheet(STATE_WORKSHEET_NAME)
    except gspread.exceptions.WorksheetNotFound:
        ws = spreadsheet.add_worksheet(title=STATE_WORKSHEET_NAME, rows=100, cols=3)
        ws.append_row(['key', 'value', 'updated_at'])
        return ws

def _greeting_state_key(group_id):
    return f"morning_greeted:{group_id}"

def read_state_value(key):
    # ตัวอ่าน state ใช้ร่วม (รอบ 21 — แยกออกมาจากตัวอ่านธงทักทายของรอบ 20 เพราะมีผู้ใช้รายที่สอง
    # คือ "ร่างนัดรอบถัดไป" ที่ต้องจำข้ามรีสตาร์ตเหมือนกัน จะได้ไม่ต้องเขียนโค้ดชีตซ้ำสองชุด)
    # คืนค่า (ok, value): ok=False = อ่านชีตไม่ได้, value=None = อ่านได้แต่ไม่มี key นี้/ค่าว่าง
    try:
        ws = get_state_worksheet()
        for row in ws.get_all_values()[1:]:
            if row and row[0] == key:
                return True, (row[1] if len(row) > 1 and row[1] else None)
        return True, None
    except Exception as e:
        print(f"State read failed for {key}: {e}")
        return False, None

def write_state_value(key, value):
    # ตัวเขียน state ใช้ร่วม: มีแถวของ key อยู่แล้วให้อัปเดต ไม่มีให้เพิ่มแถวใหม่ (value='' = ล้างค่า)
    try:
        ws = get_state_worksheet()
        now_s = datetime.now(pytz.timezone('Asia/Bangkok')).strftime('%Y-%m-%d %H:%M:%S')
        for idx, row in enumerate(ws.get_all_values()[1:], start=2):
            if row and row[0] == key:
                ws.update_cell(idx, 2, value)
                ws.update_cell(idx, 3, now_s)
                return True
        ws.append_row([key, value, now_s])
        return True
    except Exception as e:
        print(f"State write failed for {key}: {e}")
        return False

def read_persisted_greeting(group_id):
    # คืนค่า (ok, date_str): ok=False = อ่านชีตไม่ได้ (ผู้เรียกต้องถอยไปใช้หน่วยความจำ)
    # date_str=None = อ่านได้ แต่กลุ่มนี้ยังไม่มีบันทึก/ถูกคืนสิทธิ์แล้ว
    return read_state_value(_greeting_state_key(group_id))

def write_persisted_greeting(group_id, date_str):
    # บันทึกวันที่ทักล่าสุดของกลุ่ม (date_str='' = คืนสิทธิ์ตอนส่งไม่สำเร็จ) คืน True ถ้าเขียนสำเร็จ
    return write_state_value(_greeting_state_key(group_id), date_str)

def read_all_state():
    # อ่าน state ทั้งชีต bot_state ในครั้งเดียว → dict {key: value} (คืน {} ถ้าอ่านไม่ได้)
    # ผู้ใช้หลักคือตัวเตือน (รอบ 22) ที่ต้องรู้ในรอบเดียวกันว่า "วันนี้ทักทายแล้วหรือยัง + list
    # อีเวนต์ไหนไปบ้าง" — อ่านรวมครั้งเดียวต่อรอบ (60 วิ) ถูกกว่าอ่านทีละ key หลายรอบ
    try:
        ws = get_state_worksheet()
        out = {}
        for row in ws.get_all_values()[1:]:
            if row and row[0]:
                out[row[0]] = row[1] if len(row) > 1 else ''
        return out
    except Exception as e:
        print(f"State bulk read failed: {e}")
        return {}

# ===== รอบ 22: บันทึก "รายการที่ทักทายเช้า list ไปแล้ว" เป็น event ID =====
# เหตุผลที่เก็บ ID ไม่เก็บชื่อ/เวลา: ตัวเตือนต้องตัดสินใจข้าม/ไม่ข้ามแบบตรงตัว ชื่ออีเวนต์ซ้ำกันได้
# (เช่น ฉีดปลวกหลายรอบ) และเวลาแก้ได้ทีหลัง — ID คือสิ่งเดียวที่ไม่กำกวม
# รูปแบบค่า: JSON {"date": "YYYY-MM-DD", "ids": ["...", ...]} วันที่ไม่ตรงวันนี้ = หมดอายุทันที

def _greeting_listed_key(group_id):
    return f"greeting_listed:{group_id}"

def write_greeting_listed(group_id, date_str, ids):
    return write_state_value(_greeting_listed_key(group_id),
                             json.dumps({'date': date_str, 'ids': list(ids)}, ensure_ascii=False))

def parse_greeting_listed(raw, today):
    # แปลงค่าดิบจาก state เป็น list ของ event ID — วันที่ไม่ใช่ของวันนี้/รูปแบบพัง = [] (ถือว่ายังไม่ list)
    try:
        data = json.loads(raw) if raw else None
        if data and data.get('date') == today and isinstance(data.get('ids'), list):
            return data['ids']
    except Exception:
        pass
    return []

def claim_greeting_state(group_id, today, listed_ids):
    # จองสิทธิ์ "ทักทายวันนี้" พร้อมบันทึก ID รายการที่ list — ใช้โดยทักทายฝั่ง worker (รอบ 22
    # fallback) ซึ่งไม่มี reply token ให้พึ่ง ต้องจองก่อน push แบบเดียวกับหลักรอบ 18/20
    # คืน True = จองได้ (วันนี้ยังไม่มีใครทัก) / False = วันนี้ทักไปแล้ว ไม่ต้องทำอะไรต่อ
    with MORNING_GREETING_LOCK:
        if MORNING_GREETED.get('date') == today and MORNING_GREETED.get('group') == group_id:
            return False
        ok, persisted = read_persisted_greeting(group_id)
        if ok and persisted == today:
            MORNING_GREETED['date'] = today
            MORNING_GREETED['group'] = group_id
            return False
        MORNING_GREETED['date'] = today
        MORNING_GREETED['group'] = group_id
    if ok:
        write_persisted_greeting(group_id, today)
    write_greeting_listed(group_id, today, listed_ids)
    return True

def release_greeting_state(group_id):
    # คืนสิทธิ์ทักทาย (ใช้เมื่อจองแล้วแต่ push ไม่สำเร็จ) — ทั้งหน่วยความจำและชีต 2 key
    with MORNING_GREETING_LOCK:
        if MORNING_GREETED.get('group') == group_id:
            MORNING_GREETED['date'] = None
            MORNING_GREETED['group'] = None
    write_persisted_greeting(group_id, '')
    write_state_value(_greeting_listed_key(group_id), '')

def get_calendar_service():
    creds = get_google_creds()
    return build('calendar', 'v3', credentials=creds)

def get_thai_time(timestamp_ms):
    tz = pytz.timezone('Asia/Bangkok')
    dt = datetime.fromtimestamp(timestamp_ms / 1000.0, tz)
    return dt.strftime('%Y-%m-%d %H:%M:%S')

PROFILE_CACHE = {}

def get_user_display_name(user_id, group_id=None):
    # ชื่อที่แสดงของสมาชิก — ลำดับ: แคชในหน่วยความจำ → โปรไฟล์สมาชิกกลุ่ม → โปรไฟล์เพื่อน → "Unknown User"
    # เคสจริง 21 ต.ค. 2569 (แพตช์รอบ 9): log มี get_profile ตอบ 404 ซ้ำ ๆ สำหรับสมาชิกอย่างน้อย 1 คน
    # เพราะสมาชิกกลุ่มไม่จำเป็นต้องแอดบอทเป็น "เพื่อน" — โปรไฟล์เพื่อน (get_profile) จึงไม่มีของคนกลุ่มนี้
    # วิธีที่ถูก: ขอ "โปรไฟล์สมาชิกกลุ่ม" (get_group_member_profile) ซึ่งใช้ได้กับสมาชิกกลุ่มทุกคน
    # และเลิก retry 3 รอบแบบเดิม: 404 แปลว่าไม่มีข้อมูล ไม่ใช่เครือข่ายสะดุด ยิ่ง retry ยิ่งช้าและ log รก
    # แคชชื่อไว้ในหน่วยความจำด้วย (ชื่อแทบไม่เปลี่ยน) ข้อความถัด ๆ ไปของคนเดิมจะไม่ยิง API ซ้ำ
    if not user_id:
        return "Unknown User"
    if user_id in PROFILE_CACHE:
        return PROFILE_CACHE[user_id]
    name = None
    if group_id:
        try:
            name = line_bot_api.get_group_member_profile(group_id, user_id).display_name
        except Exception as e:
            print(f"Group member profile lookup failed for {user_id}: {e}")
    if not name:
        try:
            name = line_bot_api.get_profile(user_id).display_name
        except Exception as e:
            print(f"Profile lookup failed for {user_id}: {e}")
    if name:
        PROFILE_CACHE[user_id] = name
        return name
    return "Unknown User"

def gemini_retry_delay(attempt, error):
    # รอบ 18 — เคสจริง 5 พ.ย. 2569: log มี Gemini ตอบ 503 UNAVAILABLE ("model is currently
    # experiencing high demand") ตอน 15:06, 18:22 และ 19:00–19:03 แต่ retry เดิมของทุกฟังก์ชัน
    # เว้นแค่ 2 วินาทีแล้วลองใหม่ทันที 3 รอบจบในไม่กี่วินาที — สั้นกว่าระยะที่ฝั่งโมเดลแน่นอยู่มาก
    # เลยพลาดทุกรอบทั้งที่รออีกนิดอาจผ่าน หลักการ: error แบบ "เซิร์ฟเวอร์แน่นชั่วคราว" (503)
    # ต้องเว้นจังหวะให้นานขึ้นแบบขั้นบันได (5 วิ แล้ว 12 วิ) ส่วน error อื่นคงรอ 2 วิเท่าเดิม
    # เพราะส่วนใหญ่ไม่ใช่เรื่องรอแล้วหาย (เช่น 404 หรือ JSON พัง รอไปก็ไม่ช่วย)
    if '503' in str(error) or 'UNAVAILABLE' in str(error):
        return (5, 12, 12)[min(attempt, 2)]
    return 2

def analyze_text_with_gemini(text):
    if not gemini_client:
        return "บันทึกทั่วไป", text
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=f"""
วิเคราะห์ข้อความนี้: "{text}"
จัดหมวดหมู่ให้อยู่ในประเภทใดประเภทหนึ่งต่อไปนี้เท่านั้น:
- อาหาร/เครื่องดื่ม
- ซื้อของ/ใช้จ่าย
- การเดินทาง
- บันทึกทั่วไป

ตอบกลับในรูปแบบ: [หมวดหมู่] | [ข้อความสรุปสั้นๆ]
""",
            )
            parts = response.text.split("|")
            if len(parts) == 2:
                return parts[0].strip(), parts[1].strip()
            return "บันทึกทั่วไป", text
        except Exception as e:
            print(f"Gemini attempt {attempt+1} error: {e}")
            time.sleep(gemini_retry_delay(attempt, e))
    return "บันทึกทั่วไป", text

def analyze_image_with_gemini(image_bytes):
    if not gemini_client:
        return "บันทึกทั่วไป", "ส่งรูปภาพ"
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=[
                    """วิเคราะห์รูปภาพนี้ จัดหมวดหมู่ให้อยู่ในประเภทใดประเภทหนึ่งต่อไปนี้เท่านั้น:
- อาหาร/เครื่องดื่ม
- ซื้อของ/ใช้จ่าย
- การเดินทาง
- บันทึกทั่วไป

ตอบกลับในรูปแบบ: [หมวดหมู่] | [คำบรรยายรูปสั้นๆ ภาษาไทย]""",
                    types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
                ],
            )
            parts = response.text.split("|")
            if len(parts) == 2:
                return parts[0].strip(), parts[1].strip()
            return "บันทึกทั่วไป", "ส่งรูปภาพ"
        except Exception as e:
            print(f"Gemini image attempt {attempt+1} error: {e}")
            time.sleep(2)
    return "บันทึกทั่วไป", "ส่งรูปภาพ"

def upload_image_to_cloudinary(image_bytes, public_id):
    # อัปโหลดแบบ signed ผ่าน API ของ Cloudinary โดยตรง (ใช้ไลบรารีมาตรฐานล้วน ไม่ต้องลงแพ็กเกจเพิ่ม)
    cloud_name = os.environ.get('CLOUDINARY_CLOUD_NAME')
    api_key = os.environ.get('CLOUDINARY_API_KEY')
    api_secret = os.environ.get('CLOUDINARY_API_SECRET')
    if not (cloud_name and api_key and api_secret):
        print("Cloudinary env vars missing")
        return None
    try:
        timestamp = str(int(time.time()))
        folder = 'family_bot'
        # ลายเซ็น Cloudinary: พารามิเตอร์เรียงตามตัวอักษร ต่อท้ายด้วย api_secret แล้ว sha1
        to_sign = f"folder={folder}&public_id={public_id}&timestamp={timestamp}{api_secret}"
        signature = hashlib.sha1(to_sign.encode('utf-8')).hexdigest()
        data_uri = "data:image/jpeg;base64," + base64.b64encode(image_bytes).decode('utf-8')
        payload = urllib.parse.urlencode({
            'file': data_uri,
            'api_key': api_key,
            'timestamp': timestamp,
            'signature': signature,
            'folder': folder,
            'public_id': public_id,
        }).encode('utf-8')
        req = urllib.request.Request(f"https://api.cloudinary.com/v1_1/{cloud_name}/image/upload", data=payload)
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode('utf-8'))
        return result.get('secure_url')
    except Exception as e:
        print(f"Cloudinary upload error: {e}")
        return None

def append_log_row(row):
    # บันทึกแถวลง Sheets (USER_ENTERED เพื่อให้สูตร =IMAGE() แสดงรูปได้)
    for attempt in range(3):
        try:
            sheet = get_sheet()
            sheet.append_row(row, value_input_option='USER_ENTERED')
            return True
        except Exception as e:
            print(f"Attempt {attempt+1} - Error saving to Google Sheets: {e}")
            time.sleep(1)
    return False

def notify_admin(sender_name, category, summary_text, thai_time, extra_url=None):
    if not ADMIN_USER_ID:
        return
    if not TRAIN_PUSH_ENABLED:
        return
    admin_msg = (
        f"📝 **[Train] แจ้งเตือนข้อความใหม่**\n\n"
        f"👤 ผู้ส่ง: {sender_name}\n"
        f"📁 หมวดหมู่: {category}\n"
        f"💬 ข้อความ: {summary_text}\n"
        f"⏰ เวลา: {thai_time}"
    )
    if extra_url:
        admin_msg += f"\n🔗 {extra_url}"
    try:
        line_bot_api.push_message(ADMIN_USER_ID, TextSendMessage(text=admin_msg))
    except Exception as e:
        print(f"Error sending admin log: {e}")

# นัดล่าสุดที่บอทเพิ่งสร้างผ่านโหมดสร้างนัด — ใช้กับคำสั่งต่อเนื่อง "เพิ่มแจ้งเตือนล่วงหน้า..." (เพิ่ม 30 ต.ค. 2569)
LAST_EVENT = {'event_id': None, 'summary': None, 'start_time': None, 'reminders': [], 'scope': None, 'expires': None}

# ===== alias ชื่อคนในครอบครัว (เพิ่ม 31 ต.ค. 2569 ข้อ 1) =====
# เคสจริง 30 ต.ค.: ใบนัด รพ. ของอากงใช้ชื่อจริง "เทียนชัย ตั้งทอง" แต่คนในกลุ่มเรียก อากง / พ่อ / เชฟเทียน
# ถ้าไม่สอนบอท ชื่อเหล่านี้จะถูกมองเป็นคนละคน ทั้งตอนสร้างนัด (summary คนละชื่อ) และตอนถาม-ตอบตาราง
# วิธีใช้: ตารางนี้ป้อนเข้า prompt ของ AI ทุกจุดที่ตีความชื่อคน (สร้างนัด / ถาม-ตอบ / สรุปนัดจากบทสนทนา)
# ให้ AI ใช้ชื่อ canonical เขียน summary เสมอ — ไม่ใช้ substring match ในโค้ด deterministic เพราะชื่อเล่นสั้น ๆ
# เช่น "นุก" ชนกับคำว่า "สนุก" ได้ (เคสจริง: อากงพิมพ์ "สนุกดี" ในกลุ่ม) บริบทเป็นงานของ AI ไม่ใช่ของ regex
FAMILY_ALIASES = [
    ('อากง', ['อากง', 'พ่อ', 'เชฟเทียน', 'เทียนชัย ตั้งทอง', 'เทียนชัย']),
    ('อาหนุ่ย', ['อาหนุ่ย', 'หนุ่ย']),
    ('อานุก', ['อานุก', 'ช่างนุก']),
]
ALIAS_NOTE_FOR_AI = (
    "หมายเหตุชื่อคนในครอบครัว (ชื่อในกลุ่มเดียวกันคือคนเดียวกัน ห้ามมองเป็นคนละคน): "
    "อากง = พ่อ = เชฟเทียน = เทียนชัย = เทียนชัย ตั้งทอง; "
    "อาหนุ่ย = หนุ่ย; อานุก = ช่างนุก = นุก"
)
ALIAS_RULE_FOR_AI = (
    ALIAS_NOTE_FOR_AI
    + " — ถ้าข้อความเอ่ยถึงคนเหล่านี้ด้วยชื่อใดก็ตาม ให้ใช้ชื่อแรกของกลุ่ม (อากง / อาหนุ่ย / อานุก) ใน summary เสมอ"
)

# ตัวแทนชื่อแบบ deterministic สำหรับ "ชื่อเฉพาะยาว" ที่ไม่มีความกำกวม (เพิ่ม 31 ต.ค. 2569 รอบ 5)
# เหตุผล: เทสต์สด r4 prompt อย่างเดียวไม่พอ — Gemini ยังลอกชื่อจากประโยคผู้ใช้ตรง ๆ ("พานายเทียนชัย ตั้งทอง")
# ชื่อเต็ม/ชื่อเฉพาะแบบนี้แทนที่ด้วยโค้ดได้ปลอดภัย (เรียงยาวก่อนสั้น กันแทนที่ซ้อน) ส่วนชื่อสั้นกำกวมยังปล่อยให้ AI ตีบริบท
PERSON_NAME_REPLACEMENTS = [
    ('นายเทียนชัย ตั้งทอง', 'อากง'),
    ('คุณเทียนชัย ตั้งทอง', 'อากง'),
    ('เทียนชัย ตั้งทอง', 'อากง'),
    ('เชฟเทียน', 'อากง'),
    ('เทียนชัย', 'อากง'),
    ('ช่างนุก', 'อานุก'),
]

def normalize_person_names(text):
    if not text:
        return text
    out = text
    for old, new in PERSON_NAME_REPLACEMENTS:
        out = out.replace(old, new)
    return out

# ===== ความหมายเรื่องเวลาของนัด 2 แบบ (นายอธิบาย 31 ต.ค. 2569 รอบ 7) =====
# แบบที่ 1 นัดไป รพ.: หัวใจคือ "แจ้งเตือนล่วงหน้า 1 วัน" (ไว้เตรียมตัว/เอกสาร) ส่วนเวลาในใบนัดคือเวลาเจอหมอ
#   ไม่ใช่เวลาออกบ้าน — บ้านนี้ออกบ้าน 07:00 ไม่เกิน 08:00 สำหรับนัดเช้า ส่วนนัดบ่าย (ไม่บ่อย) ออกก่อนเที่ยง
# แบบที่ 2 นัดออกไปข้างนอกทั่วไป: หัวใจคือ "เวลาออกบ้าน" ที่ชัดเจน (เช่น 07:00/08:00 หรือไปห้าง/กินข้าวเที่ยง ~10:00–10:30)
#   ถ้าไม่ระบุ บอทถาม "ออกบ้านกี่โมง" ตามหลังได้เลย — นายบอกถามทุกครั้งก็ยังได้ ทุกคนในกลุ่มจะได้รู้พร้อมกัน
HOSPITAL_KEYWORDS = ['โรงพยาบาล', 'รพ.', 'หาหมอ', 'พบหมอ', 'พบแพทย์', 'หมอนัด', 'คลินิก', 'ทำฟัน', 'ทันต',
                     'เจาะเลือด', 'เอกซเรย์', 'x-ray', 'mri', 'ตรวจสุขภาพ', 'ฉีดวัคซีน', 'ใบนัด',
                     # รอบ 26 (เคาะเพิ่ม 14 พ.ย. 2569): เติมคำจากออดิตนัดอากง 12 พ.ย. 2569 — นัดจริงในปฏิทิน
                     # ชื่อ "ตรวจเวชศาสตร์ครอบครัว" / "ห้องตรวจเวชศาสตร์นิวเคลียร์" / "หมอมะเร็ง ห้อง 110" /
                     # "CT scan" ไม่ชนคำเดิมสักคำ เลยไม่ถูกจำแนกเป็นนัด รพ. (สรุปนัดหาหมอข้อ 5 ไม่เห็น,
                     # กฎเตือนข้อ 2 ไม่ครอบคลุม) — เติม 6 คำนี้เข้าชุดหลักชุดเดียว ไม่สร้างนิยามแยก
                     # จงใจไม่เติมคำว่า 'หมอ' เดี่ยว ๆ กันชนนัดหมอดู/หมอนวด และไม่เติม 'ตรวจ' เดี่ยว ๆ กันชนตรวจรถ/ตรวจงาน
                     'ห้องตรวจ', 'นิวเคลียร์', 'เวชศาสตร์', 'มะเร็ง', 'ct scan', 'ซีที',
                     # รอบ 30: เติมคำอังกฤษจากระบบนัดของ รพ. เอง — ข้อความจากระบบ รพ. เขียน
                     # 'Nuclear Medicine'/'Bone Scan' เป็นภาษาอังกฤษ (เคส Bone Scan อากง 1 ธ.ค. 2569:
                     # อีเวนต์เดิมชื่อ 'นัด nuclear' ไม่ชนคำไทยสักคำ เลยไม่ถูกจำแนกเป็นนัด รพ.
                     # ทั้งในสรุปนัดหมอและด่านกันซ้ำ) — เติมเข้าชุดหลักชุดเดียวตามแบบรอบ 26
                     'nuclear', 'bone scan']

def is_hospital_appointment(*texts):
    joined = ' '.join(t for t in texts if t).lower()
    return any(k in joined for k in HOSPITAL_KEYWORDS)

def ensure_hospital_reminders(reminder_list, *texts):
    # นัด รพ. ต้องมีเตือนล่วงหน้า 1 วันเสมอ (ถ้าผู้ใช้ยังไม่ได้กำหนดไว้) — คืนรายการเรียงมากไปน้อย สูงสุด 5 ค่า
    if not is_hospital_appointment(*texts):
        return reminder_list
    return sorted(set([1440] + [int(m) for m in reminder_list]), reverse=True)[:5]

PENDING_DEPARTURE = {'event_id': None, 'summary': None, 'scope': None, 'expires': None}
DEPARTURE_QUESTION = ("🚗 นัดนี้ออกบ้านกันกี่โมงครับ? พิมพ์บอกสั้น ๆ ได้เลย (เช่น \"ออกบ้าน 7 โมง\") "
                      "บอทจะจดลงนัดให้ทุกคนเห็นครับ")
STAY_HOME_KEYWORDS = ['ทานยา', 'กินยา', 'เข้านอน', 'เปิดไฟ', 'ปิดไฟ', 'ออกกำลังกาย']

# รอบ 23 ข้อ 2 — นัดที่ "คนนอกเป็นฝ่ายเดินทางเข้ามาที่บ้าน" ไม่ต้องถามเวลาออกบ้าน
# เคสต้นเหตุ: นัด "ช่างมาตัดต้นไม้ใหญ่" ที่บ้านเชียงใหม่ อ. 10 พ.ย. 2569 — บอทถาม "ออกบ้านกี่โมง"
# ทั้งที่ช่างเป็นฝ่ายเข้ามาหาเรา คนในบ้านไม่ได้ออกไปไหน คำถามเลยกลายเป็นเรื่องน่ารำคาญเปล่า ๆ
# วิธีแก้แบบ deterministic: เจอคำสัญญาณกลุ่ม "ผู้มาเยือน" = ไม่ถาม แต่มีข้อยกเว้นสำคัญคือ
# เคส "ไปหาช่างที่ร้าน" — มีคำว่า ช่าง เหมือนกันแต่ทิศการเดินทางกลับด้าน (เราเป็นฝ่ายออกไป)
# จึงกันด้วยคำนำกลุ่มออกไปข้างนอก (ไปหา/ไปร้าน) ถ้ามีคำกลุ่มนี้ให้ข้ามกฎผู้มาเยือนไปเลย
VISITOR_COMING_KEYWORDS = ['ช่าง', 'มาตัด', 'มาฉีด', 'มาซ่อม', 'มาส่ง', 'เข้ามา',
                           'มาที่บ้าน', 'มารับของที่บ้าน']
GO_OUT_HINTS = ['ไปหา', 'ไปร้าน', 'ไปที่ร้าน']

# รอบ 24 — นัด "ดูการถ่ายทอดสดที่บ้าน" ไม่ต้องถามเวลาออกบ้าน
# เคสจริง 10 พ.ย. 2569: อากงลงนัด "ถ่ายทอดสดฟุตบอล U23 เวียดนาม-ไทย ไทยรัฐทีวีช่อง 32" 19:00
# บอทยังถาม "ออกบ้านกี่โมง" ทั้งที่งานแบบนี้ทั้งบ้านดูกันที่บ้านเสมอ — เจอคำกลุ่มดูจอใน
# หัวข้อ/ข้อความต้นทาง = ถือเป็นกิจกรรมที่บ้าน ไม่ถามตั้งแต่ต้น (คู่กับแพตช์ฝั่งคำตอบใน
# handle_departure_answer ที่กันเคสต้นทางไม่มีคำใบ้แล้วมีคนมาตอบทีหลังว่า "อยู่บ้าน")
WATCH_AT_HOME_KEYWORDS = ['ถ่ายทอดสด', 'ดูบอล', 'ดูทีวี']

def should_ask_departure(summary, source_text, recurrence):
    # ไม่ถามกับนัดทำซ้ำ (กิจวัตร) และนัดที่ทำที่บ้าน ไม่ต้อง "ออกบ้าน" ไปไหน
    if recurrence:
        return False
    joined = f"{summary or ''} {source_text or ''}"
    if any(k in joined for k in STAY_HOME_KEYWORDS):
        return False
    # รอบ 24: นัดดูถ่ายทอดสด/ดูบอล/ดูทีวี = กิจกรรมที่บ้าน ไม่ถามออกบ้าน
    if any(k in joined for k in WATCH_AT_HOME_KEYWORDS):
        return False
    # รอบ 23 ข้อ 2: คนที่จะเดินทางคือคนนอกที่เข้ามาที่บ้าน ไม่ใช่คนในบ้านออกไป — ไม่ถาม
    # (เว้นแต่ข้อความชี้ว่าเราเป็นฝ่ายออกไปหาเขา เช่น "ไปหาช่างที่ร้าน" ให้ถามตามปกติ)
    if not any(g in joined for g in GO_OUT_HINTS) \
            and any(k in joined for k in VISITOR_COMING_KEYWORDS):
        return False
    return True

def remember_departure_question(summary, scope):
    if not LAST_EVENT.get('event_id'):
        return
    PENDING_DEPARTURE['event_id'] = LAST_EVENT['event_id']
    PENDING_DEPARTURE['summary'] = summary
    PENDING_DEPARTURE['scope'] = scope
    PENDING_DEPARTURE['expires'] = datetime.now(pytz.timezone('Asia/Bangkok')) + timedelta(minutes=10)

def parse_departure_time(text):
    # คำตอบเวลาออกบ้านสั้น ๆ เช่น "7 โมง" / "ออกบ้าน 7 โมงครึ่ง" / "ออกบ้านตอนสองทุ่ม" → (ชั่วโมง, นาที) หรือ None
    t = (text or '').strip()
    if len(t) > 30:
        return None
    if any(v in t for v in QA_CREATE_VERBS) or 'ไหม' in t or 'มั้ย' in t or '?' in t:
        return None
    if not any(w in t for w in ['โมง', 'ทุ่ม', 'ตี', ':', 'เที่ยง']):
        return None
    if 'ก่อนเที่ยง' in t:
        return None  # "ออกก่อนเที่ยง" เป็นช่วงเวลา ไม่ใช่เวลาตายตัว — ไม่ตีความเป็น 12:00 มั่ว ๆ
    seg = _normalize_thai_clock_words(t)
    half = 30 if 'ครึ่ง' in seg else 0
    m = re.search(r'(\d{1,2})[:.](\d{2})', seg)
    if m:
        return int(m.group(1)) % 24, int(m.group(2)) % 60
    m = re.search(r'บ่าย\s*(\d{1,2})', seg)
    if m:
        return 12 + (int(m.group(1)) % 12), half
    m = re.search(r'ตี\s*(\d{1,2})', seg)
    if m:
        return int(m.group(1)) % 12, half
    m = re.search(r'(\d{1,2})\s*ทุ่ม', seg)
    if m:
        return (18 + int(m.group(1))) % 24, half
    m = re.search(r'(\d{1,2})\s*โมง', seg)
    if m:
        h = int(m.group(1)) % 12
        if 'เย็น' in seg and h < 12:
            h += 12
        return h, half
    if 'เที่ยงคืน' in seg:
        return 0, 0
    if 'เที่ยง' in seg:
        return 12, 0
    return None

def parse_clock_segment(seg):
    # แปลงชิ้นข้อความสั้น ๆ ที่มีเวลา เช่น " 9.50 น. นะครับ" / " 9 โมงครึ่ง" → (ชั่วโมง, นาที) หรือ None
    # กฎแปลงเวลาใช้ชุดเดียวกับ parse_departure_time แต่ไม่มีด่านกัน (ความยาว/คำถาม) เพราะผู้เรียก
    # ตัดชิ้นข้อความหลังคำว่า ล้อหมุน/ออกบ้าน มาให้แล้ว (รอบ 21)
    seg = _normalize_thai_clock_words(seg or '')
    half = 30 if 'ครึ่ง' in seg else 0
    m = re.search(r'(\d{1,2})[:.](\d{2})', seg)
    if m:
        return int(m.group(1)) % 24, int(m.group(2)) % 60
    m = re.search(r'บ่าย\s*(\d{1,2})', seg)
    if m:
        return 12 + (int(m.group(1)) % 12), half
    m = re.search(r'ตี\s*(\d{1,2})', seg)
    if m:
        return int(m.group(1)) % 12, half
    m = re.search(r'(\d{1,2})\s*ทุ่ม', seg)
    if m:
        return (18 + int(m.group(1))) % 24, half
    m = re.search(r'(\d{1,2})\s*โมง', seg)
    if m:
        h = int(m.group(1)) % 12
        if 'เย็น' in seg and h < 12:
            h += 12
        return h, half
    if 'เที่ยงคืน' in seg:
        return 0, 0
    if 'เที่ยง' in seg:
        return 12, 0
    return None

DEPARTURE_LEAD_WORDS = ['ล้อหมุน', 'ออกเดินทาง', 'ออกจากบ้าน', 'ออกบ้าน', 'ออกกัน']

def extract_stated_departure(text):
    # รอบ 21 — เคสจริง 6 พ.ย. 2569: อาหนุ่ยพิมพ์นัดไปแอร์พอร์ทพร้อมบอก "ล้อหมุน 9.50 น."
    # มาในข้อความเดียวกัน ตัวแยกนัดใช้ 09:50 เป็นเวลาเริ่มถูกแล้ว แต่ตัวถาม "ออกบ้านกี่โมง"
    # ไม่รู้ว่าเวลานั้นคือเวลาออกบ้านที่ผู้พูดให้มาแล้ว จึงถามซ้ำและไม่มีใครตอบ
    # ฟังก์ชันนี้ตรวจข้อความต้นทางแบบ deterministic: เจอคำนำเวลาออกบ้าน + เวลาตามหลังในระยะใกล้
    # ให้ถือว่าผู้สั่ง "บอกเวลาออกบ้านมาแล้ว" — ผู้เรียก (โฟลว์สร้างนัด) จะจดลงนัดให้เลย ไม่ถามซ้ำ
    t = text or ''
    for w in DEPARTURE_LEAD_WORDS:
        idx = t.find(w)
        if idx >= 0:
            got = parse_clock_segment(t[idx + len(w): idx + len(w) + 18])
            if got:
                return got
    return None

def record_departure_on_event(event_id, hh, mm):
    # จดบรรทัด "🚗 เวลาออกบ้าน: HH:MM น." ลง description ของนัด (รูปแบบเดียวทุกโฟลว์ —
    # แยกออกมาจาก handle_departure_answer เดิมในรอบ 21 เพื่อให้โฟลว์ "บอกมาพร้อมคำสั่งนัด"
    # ใช้ตัวจดตัวเดียวกัน ไม่ต้องเขียนซ้ำ) คืน True ถ้าสำเร็จ/มีบรรทัดอยู่แล้ว
    try:
        service = get_calendar_service()
        ev = service.events().get(calendarId=FAMILY_CALENDAR_ID, eventId=event_id).execute()
        desc = ev.get('description', '') or ''
        line = f"🚗 เวลาออกบ้าน: {hh:02d}:{mm:02d} น."
        if line not in desc:
            service.events().patch(
                calendarId=FAMILY_CALENDAR_ID,
                eventId=event_id,
                body={'description': insert_before_remind_marker(desc, line)},
            ).execute()
        return True
    except Exception as e:
        print(f"Record departure error: {e}")
        return False

# รอบ 24 — คำตอบกลุ่ม "อยู่บ้าน ไม่ได้ออกไปไหน" ต่อคำถามออกบ้าน
# เคสจริง 10 พ.ย. 2569: บอทลงนัดถ่ายทอดสดฟุตบอลให้อากงแล้วถาม "ออกบ้านกี่โมง" อากงตอบ
# "ดูทีวีที่บ้าน" (10:38) แต่ตัวรับคำตอบเดิมรับเฉพาะคำตอบที่มี "เวลา" อยู่ข้างใน — ข้อความนี้
# ไม่มีเวลา จึงตกผ่านทุกโฟลว์และบอทเงียบสนิท คนตอบคำถามที่บอทถามแล้วโดนเงียบใส่คือจุดที่
# เสียความไว้ใจของคนในบ้านที่สุด กฎเหล็กของแพตช์นี้: ปิดโฟลว์ได้เฉพาะเมื่อมีคำถามออกบ้าน
# "ค้างอยู่จริง" (scope ตรงกัน + ยังไม่หมดอายุ 10 นาที) เท่านั้น — ข้อความ "ที่บ้าน" ลอย ๆ
# ในวันปกติที่บอทไม่ได้ถามอะไรไว้ ต้องเงียบเหมือนเดิม ห้ามบอทโผล่มาตอบเอง
# แบ่ง 2 ชั้น: คำปฏิเสธชัด (ไม่ไปไหน/ไม่ได้ออก) ชนะทันทีแม้ข้อความจะมีเวลาอื่นปนอยู่ ส่วนคำ
# กลุ่มอยู่บ้านทั่วไป (ที่บ้าน/ดูทีวี) ใช้เฉพาะเมื่อแกะเวลาออกบ้านไม่ออก กันเคสอย่าง
# "แวะที่บ้านก่อน ออกบ้าน 6 โมง" ถูกตีความเป็นอยู่บ้านผิด ๆ
DEPARTURE_STAY_HOME_STRONG = ['ไม่ไปไหน', 'ไม่ได้ออก', 'ไม่ออกบ้าน', 'ไม่ต้องออก']
DEPARTURE_STAY_HOME_WORDS = ['อยู่บ้าน', 'ที่บ้าน', 'ดูทีวี', 'ดูบอล', 'ดูถ่ายทอดสด', 'นอนดู']

def handle_departure_answer(event, msg_text):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่ใช่คำตอบเวลาออกบ้านของนัดที่บอทถามค้างไว้
    _scope = qa_scope(event)
    _now = datetime.now(pytz.timezone('Asia/Bangkok'))
    _pending_ok = (PENDING_DEPARTURE.get('event_id') and PENDING_DEPARTURE.get('scope') == _scope
                   and PENDING_DEPARTURE.get('expires') and _now <= PENDING_DEPARTURE['expires'])
    _t = msg_text or ''
    if _pending_ok and any(w in _t for w in DEPARTURE_STAY_HOME_STRONG):
        _summary = PENDING_DEPARTURE.get('summary', 'นัดหมาย')
        _eid = PENDING_DEPARTURE.get('event_id')
        PENDING_DEPARTURE['event_id'] = None
        # รอบ 29 ข้อ E: โฟลว์ออกบ้านจบ (เคสนี้ไม่ต้องออกบ้าน) → เริ่มเช็กลิสต์ถาม
        # ขั้นตอนพิเศษ/เงื่อนไขผูกนัดอื่นต่อท้ายข้อความนี้เลย
        return _start_appt_checklist(_scope, _eid, f"รับทราบครับ นัด \"{_summary}\" อยู่บ้านกัน ไม่ต้องออกบ้านครับ")
    parsed = parse_departure_time(msg_text)
    if not parsed:
        # รอบ 24: แกะเวลาไม่ออก แต่เป็นคำตอบ "อยู่บ้าน" ต่อคำถามที่ค้างอยู่ → ปิดโฟลว์พร้อมตอบรับทราบ
        if _pending_ok and any(w in _t for w in DEPARTURE_STAY_HOME_WORDS):
            _summary = PENDING_DEPARTURE.get('summary', 'นัดหมาย')
            _eid = PENDING_DEPARTURE.get('event_id')
            PENDING_DEPARTURE['event_id'] = None
            # รอบ 29 ข้อ E: โฟลว์ออกบ้านจบ (เคสนี้ไม่ต้องออกบ้าน) → เริ่มเช็กลิสต์ต่อ
            return _start_appt_checklist(_scope, _eid, f"รับทราบครับ นัด \"{_summary}\" อยู่บ้านกัน ไม่ต้องออกบ้านครับ")
        return None
    scope = qa_scope(event)
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    if (not PENDING_DEPARTURE.get('event_id') or PENDING_DEPARTURE.get('scope') != scope
            or not PENDING_DEPARTURE.get('expires') or now > PENDING_DEPARTURE['expires']):
        return None
    hh, mm = parsed
    if not record_departure_on_event(PENDING_DEPARTURE['event_id'], hh, mm):
        return None
    summary = PENDING_DEPARTURE.get('summary', 'นัดหมาย')
    _eid = PENDING_DEPARTURE.get('event_id')
    PENDING_DEPARTURE['event_id'] = None
    # รอบ 29 ข้อ E: ตอบเวลาออกบ้านจบ = ปิดโฟลว์นัด → เริ่มเช็กลิสต์ถามขั้นตอนพิเศษ/
    # เงื่อนไขผูกนัดอื่นต่อท้ายข้อความนี้เลย (คำตอบจะถูกจดลง description ของนัดนั้น)
    return _start_appt_checklist(scope, _eid, f"🚗 รับทราบครับ นัด \"{summary}\" ออกบ้าน {hh:02d}:{mm:02d} น. นะครับ (จดลงปฏิทินให้แล้วครับ)")

# ===== รอบ 21: ร่างนัดรอบถัดไปจาก "ข้อความรายงาน" (เสนอร่าง + รอยืนยัน ไม่ลงเอง) =====
# เคสจริง 6 พ.ย. 2569: อาหนุ่ยรายงานในกลุ่มว่า "เสร็จเรียบร้อย ฉีดยาปลวก พ่นยุง" แล้วตามด้วย
# "อีก 4 เดือนมาใส่ซ้ำรอบ 2" — เป็นการเล่าให้บ้านฟัง ไม่ได้สั่งบอท ตามกฎประตูเข้มเดิมบอทจึง
# ไม่แตะต้อง (ถูกต้องในแง่ไม่ลงนัดเองโดยไม่มีใครสั่ง) แต่ข้อมูล "รอบถัดไป" เกือบหายไปกับบทสนทนา
# ทางออกชั้นกลางตามแนวเดียวกับโหมดสรุปนัด/ใบนัดรูป: AI/โค้ด "เสนอร่าง" ได้ แต่ "ลงปฏิทิน"
# ต้องมีสมาชิกยืนยันก่อนเสมอ — รอบนี้ใช้ด่าน deterministic ล้วน (ไม่เรียก Gemini):
# ต้องมีครบ 3 อย่างในจังหวะเดียวกัน: (1) ข้อความมีคำว่างานนี้ "ทำซ้ำ" (2) มีระยะห่างรอบ
# (อีก N เดือน/สัปดาห์/...) และ (3) วันนี้มีอีเวนต์บริการที่ "จบไปแล้ว" ให้จับคู่เป็นต้นแบบ
# ร่างเก็บลงชีต bot_state (state ถาวรจากรอบ 20) หมดอายุเที่ยงคืนวันเดียวกัน
# ถ้าชีตเขียนไม่ได้ = ไม่เสนอร่างเลย เพราะร่างที่บอทจำไม่ได้จะกลายเป็นนัดผีตอนมีคนพิมพ์ยืนยัน

FOLLOWUP_DRAFT_KEY_PREFIX = "followup_draft:"
FOLLOWUP_CYCLE_RE = re.compile(r'อีก\s*(\d+)\s*(เดือน|สัปดาห์|อาทิตย์|วัน|ปี)')
FOLLOWUP_REPEAT_WORDS = ['ใส่ซ้ำ', 'ทำซ้ำ', 'ฉีดซ้ำ', 'พ่นซ้ำ', 'รอบสอง', 'รอบ 2', 'รอบต่อไป',
                         'รอบหน้า', 'ครั้งต่อไป', 'นัดอีกครั้ง', 'มาอีกครั้ง', 'ซ้ำรอบ']
FOLLOWUP_BASE_EXCLUDE = ['เปิดไฟ', 'วันพระ', 'น้ำดื่มมาส่ง', '(รอบถัดไป)']

def _add_months(dt, months):
    # บวกเดือนแบบปฏิทิน (วันที่เกินสิ้นเดือนให้หดเป็นวันสุดท้ายของเดือนนั้น เช่น 31 ม.ค. + 1 เดือน → 28/29 ก.พ.)
    total = (dt.year * 12 + (dt.month - 1)) + months
    y, m = divmod(total, 12)
    m += 1
    last_day = [31, 29 if (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28,
                31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
    return dt.replace(year=y, month=m, day=min(dt.day, last_day))

def detect_followup_cycle(text):
    # คืน (จำนวน, หน่วย) ถ้าข้อความมีทั้งคำ "ทำซ้ำ" และ "ระยะห่างรอบ" ครบ ไม่งั้น None
    t = text or ''
    if not any(w in t for w in FOLLOWUP_REPEAT_WORDS):
        return None
    m = FOLLOWUP_CYCLE_RE.search(t)
    if not m:
        return None
    return int(m.group(1)), m.group(2)

def fetch_recent_service_event(now):
    # หาอีเวนต์ต้นแบบสำหรับรอบถัดไป: อีเวนต์ของ "วันนี้" ที่จบไปแล้ว (end <= now) ล่าสุด
    # เหตุผลที่ต้องจบแล้ว: ข้อความรายงานเกิดหลังงานเสร็จเสมอ อีเวนต์ที่ยังไม่เริ่ม/กำลังดำเนิน
    # (เช่น ช่างอลูมิเนียม 10:00 ในเช้าวันเดียวกัน) ไม่ใช่งานที่ถูกรายงาน — ถ้าเลือกจากเวลาเริ่ม
    # ล่าสุดอย่างเดียวจะจับคู่ผิดตัว (เคสจริง 6 พ.ย.: ข้อความมา 10:08 มีอีเวนต์ 08:30 ฉีดปลวก
    # ที่จบแล้ว กับ 10:00 ช่างที่เพิ่งเริ่ม) ข้ามอีเวนต์ทั้งวัน/งานประจำ/ร่างรอบถัดไปด้วยกันเอง
    try:
        service = get_calendar_service()
        day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        best = None
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            s = (e.get('start') or {}).get('dateTime')
            en = (e.get('end') or {}).get('dateTime')
            if not summary or not s or not en:
                continue
            if any(x in summary for x in FOLLOWUP_BASE_EXCLUDE):
                continue
            end_dt = datetime.fromisoformat(en).astimezone(now.tzinfo)
            if end_dt > now:
                continue
            start_dt = datetime.fromisoformat(s).astimezone(now.tzinfo)
            reminders = parse_remind_marker(e.get('description', '') or '') or [30]
            if best is None or end_dt > best['end_dt']:
                best = {'summary': summary, 'start_dt': start_dt, 'end_dt': end_dt,
                        'reminders': reminders}
        return best
    except Exception as e:
        print(f"Followup base event check failed: {e}")
        return None

def handle_followup_report(event, msg_text, now=None):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่เกี่ยวกับโฟลว์ร่างนัดรอบถัดไป
    # ลำดับ: (ก) ถ้ามีร่างรออยู่ → ข้อความนี้อาจเป็นคำยืนยัน/ปฏิเสธ (ข) ถ้าไม่มีร่าง →
    # ข้อความนี้อาจเป็นรายงานที่ควรเสนอร่าง หมายเหตุ: โฟลว์นี้ถูกเรียกหลังโฟลว์ร่างอื่น ๆ
    # (สรุปนัด/เที่ยวบิน/ใบนัด) ใน handle_text_message ร่างของโฟลว์อื่นจึงมีสิทธิ์ก่อนเสมอ
    group_id = getattr(event.source, 'group_id', None)
    if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    key = FOLLOWUP_DRAFT_KEY_PREFIX + group_id
    ok, raw = read_state_value(key)
    draft = None
    if ok and raw:
        try:
            draft = json.loads(raw)
        except Exception:
            draft = None
    if draft:
        try:
            expires = datetime.fromisoformat(draft['expires']).astimezone(tz)
        except Exception:
            expires = None
        if expires and now <= expires:
            if draft.get('choices'):
                if is_reject_word(msg_text):
                    write_state_value(key, '')
                    return "รับทราบครับ ไม่ยกเลิกนัดใด ๆ นะครับ นัดยังอยู่ตามเดิมครับ"
                choice = normalize_short(msg_text)
                if choice.isdigit() and 1 <= int(choice) <= len(draft['choices']):
                    picked = draft['choices'][int(choice) - 1]
                    match = {'id': picked['id'], 'summary': picked['summary'],
                             'start_dt': datetime.fromisoformat(picked['start']).astimezone(tz)}
                    return _save_cancel_draft(key, match, now, draft.get('from_text', ''))
                return None
            if is_reject_word(msg_text):
                write_state_value(key, '')
                return "รับทราบครับ ไม่ลงนัดรอบถัดไปให้นะครับ"
            if normalize_short(msg_text) == 'ลงนัด' or is_confirm_word(msg_text):
                link = add_to_calendar(draft['summary'], draft['start_time'],
                                       draft.get('reminder_minutes') or [30])
                if link:
                    write_state_value(key, '')
                    LAST_EVENT['scope'] = qa_scope(event)
                    # รอบ 23 ข้อ 1: โชว์เวลาแบบมนุษย์อ่านง่าย ไม่โชว์ ISO ดิบ (เหตุผลเดียวกับ
                    # จุดยืนยันนัดหลักด้านล่าง — เคสนัดช่างตัดต้นไม้ 10 พ.ย. 2569)
                    try:
                        start_human = fmt_thai_datetime(datetime.fromisoformat(draft['start_time']))
                    except Exception:
                        start_human = draft['start_time']
                    return (f"📅 **ลงปฏิทินให้แล้วครับ!**\n"
                            f"📌 หัวข้อ: {draft['summary']}\n"
                            f"⏰ เริ่ม: {start_human}\n"
                            f"(นัดรอบถัดไปจากการรายงานในกลุ่ม ยืนยันโดยสมาชิกแล้ว)")
                return "❌ ลงปฏิทินไม่สำเร็จครับ ร่างยังอยู่ ลองพิมพ์ \"ลงนัด\" อีกครั้งนะครับ"
            return None  # ข้อความอื่นระหว่างร่างรออยู่ — ไม่เสนอร่างซ้ำ ไม่แย่งบทสนทนา
        write_state_value(key, '')  # ร่างหมดอายุแล้ว — ล้างทิ้งก่อนพิจารณาข้อความนี้ต่อ
    # (ข) เสนอร่างใหม่: ต้องไม่ใช่คำถาม และต้องมีสัญญาณรอบ + อีเวนต์ต้นแบบที่จบแล้ววันนี้
    if any(q in msg_text for q in ['ไหม', 'มั้ย', '?', 'เมื่อไหร่', 'หรือยัง']):
        return None
    cyc = detect_followup_cycle(msg_text)
    if not cyc:
        return None
    base = fetch_recent_service_event(now)
    if not base:
        return None
    amount, unit = cyc
    if unit == 'เดือน':
        nd = _add_months(base['start_dt'], amount)
    elif unit == 'ปี':
        nd = _add_months(base['start_dt'], amount * 12)
    elif unit in ('สัปดาห์', 'อาทิตย์'):
        nd = base['start_dt'] + timedelta(weeks=amount)
    else:
        nd = base['start_dt'] + timedelta(days=amount)
    draft = {
        'summary': base['summary'] + ' (รอบถัดไป)',
        'start_time': nd.strftime('%Y-%m-%dT%H:%M:%S'),
        'reminder_minutes': base['reminders'],
        'expires': now.replace(hour=23, minute=59, second=59).isoformat(),
        'from_text': (msg_text or '')[:80],
    }
    if not write_state_value(key, json.dumps(draft, ensure_ascii=False)):
        return None  # จำร่างไม่ได้ = ไม่เสนอ (ดูคอมเมนต์หัวส่วน)
    return (f"🗓️ ได้ยินว่าอีก {amount} {unit}มีรอบถัดไปของ \"{base['summary']}\" ครับ "
            f"เราทำร่างนัดไว้ให้เป็น **{fmt_thai_datetime(nd)}**\n"
            f"ถ้าให้ลงปฏิทิน พิมพ์ \"ลงนัด\" ได้เลยครับ ไม่ต้องการพิมพ์ \"ไม่เอา\" "
            f"(ร่างนี้หมดอายุเที่ยงคืนวันนี้ครับ)")

# ===== รอบ 23 ข้อ 7: ตรวจจับ "การเลื่อนนัด" จากข้อความกลุ่มที่ไม่ได้ @ บอท =====
# เคสจริง 10 พ.ย. 2569: อาหนุ่ยพิมพ์ในกลุ่มว่าช่างตัดไม้ติดงานอื่น ขอเลื่อนเป็นวันพรุ่งนี้
# โดย @ อากงกับอานุก ไม่ได้ @ บอท — log ขึ้น "Appointment extract: is_appointment=False"
# บอทเงียบสนิทและนัด "ช่างมาตัดต้นไม้ใหญ่" ยังค้างอยู่ที่เดิมทั้งที่ทั้งบ้านรู้ว่าเลื่อนแล้ว
# บทเรียน: ข่าวเลื่อนนัดในบ้านนี้มักเป็นการ "แจ้งให้คนในบ้านฟัง" ไม่ใช่ "คำสั่งถึงบอท"
# ประตูคำสั่งเข้มแบบเดิมจึงมองไม่เห็นเสมอ ออกแบบตามหลักเดียวกับร่างนัดรอบ 21:
# "ตรวจจับได้กว้าง แต่ลงมือต้องมีคนยืนยันก่อน" —
# (1) ประตูคำ deterministic: มีคำเลื่อน/ยกเลิกนัด และไม่ใช่ประโยคคำถาม และไม่ได้ @ บอท
# (2) จับคู่อีเวนต์ที่จะถึงภายใน 7 วันจากสตริงร่วมที่ยาวพอ — ไม่ match หรือ match หลายตัว = เงียบ
# (3) สกัดวันเป้าหมาย (พรุ่งนี้/มะรืนนี้/ชื่อวัน/วันที่ N) ไม่เจอ = เงียบ เพราะโฟลว์นี้
#     "เลื่อนได้อย่างเดียว ห้ามลบอีเวนต์" (คำว่า ยกเลิกนัด ที่ไม่มีวันใหม่จึงไม่เข้าข่าย)
#     เวลาเป้าหมายไม่ระบุ = ใช้เวลาเดิมของอีเวนต์
# (4) เสนอร่างในกลุ่มด้วย reply (ไม่กินโควตา push) เก็บร่างลงชีต bot_state หมดอายุ 24 ชม.
#     ลงมือเมื่อสมาชิกพิมพ์ "ตกลง" เท่านั้น "ไม่เอา" = ทิ้งร่าง
# (5) การลงมือคือ patch เฉพาะ start/end ของอีเวนต์เดิม — description และแท็ก [remind:...]
#     ไม่ถูกแตะต้อง ห้ามสร้างอีเวนต์ใหม่จากโฟลว์นี้เด็ดขาด

RESCHEDULE_DRAFT_KEY_PREFIX = "reschedule_draft:"
RESCHEDULE_WORDS = ['ขอเลื่อน', 'เลื่อนนัด', 'เลื่อนเป็น', 'เลื่อนไป', 'เลื่อน',
                    'เปลี่ยนเป็น', 'ย้ายนัด', 'ยกเลิกนัด']
RESCHEDULE_EXCLUDE_SUMMARY = ['เปิดไฟ', 'วันพระ', 'น้ำดื่มมาส่ง']
RESCHEDULE_WEEKDAY_SHORT = {'จันทร์': 0, 'อังคาร': 1, 'พุธ': 2, 'พฤหัส': 3,
                             'ศุกร์': 4, 'เสาร์': 5, 'อาทิตย์': 6}

def _longest_common_substring_len(a, b):
    # ความยาวสตริงร่วมต่อเนื่องที่ยาวที่สุดของสองข้อความ — ใช้จับคู่คีย์เวิร์ดแบบไม่ต้องตัดคำไทย
    # (ข้อความนัด/ข้อความแชตสั้นทั้งคู่ ต้นทุนการคำนวณจึงไม่มีปัญหา)
    if not a or not b:
        return 0
    prev = [0] * (len(b) + 1)
    best = 0
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best

def match_reschedule_event(text, now):
    # จับคู่ข้อความเลื่อนนัดกับอีเวนต์ 1 ตัวภายใน 7 วันข้างหน้า (รวมวันนี้ทั้งวัน กันเคสรายงาน
    # หลังเวลาเริ่มนัดผ่านไปแล้ว) — เกณฑ์สตริงร่วม >= 4 ตัวอักษร: ตั้งใจให้เป็นสัญญาณอ่อน
    # (เช่น "ช่าง" ในเคสต้นเหตุยาว 4 พอดี) เพราะด่านความปลอดภัยจริงคือ "ร่าง + คนพิมพ์ยืนยัน"
    # และถ้า match ได้หลายตัว (เช่น มีงานช่างสองงานในสัปดาห์เดียวกัน) ให้เงียบไว้ก่อนเสมอ
    try:
        service = get_calendar_service()
        day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        horizon = day_start + timedelta(days=7)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=horizon.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        flat_text = (text or '').replace(' ', '')
        hits = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            s = (e.get('start') or {}).get('dateTime')
            en = (e.get('end') or {}).get('dateTime')
            if not summary or not s or not en:
                continue  # ข้ามอีเวนต์ทั้งวัน/ไม่มีเวลา
            if any(x in summary for x in RESCHEDULE_EXCLUDE_SUMMARY):
                continue  # งานประจำ/รายการที่ตัวเตือนจัดการแยกอยู่แล้ว ไม่ใช่เรื่องที่จะมีใครเลื่อนในแชต
            if _longest_common_substring_len(flat_text, summary.replace(' ', '')) >= 4:
                hits.append({'id': e.get('id'), 'summary': summary,
                             'start_dt': datetime.fromisoformat(s).astimezone(now.tzinfo),
                             'end_dt': datetime.fromisoformat(en).astimezone(now.tzinfo)})
        return hits[0] if len(hits) == 1 else None
    except Exception as e:
        print(f"Reschedule match failed: {e}")
        return None

def parse_reschedule_target_date(text, now):
    # สกัด "วันเป้าหมาย" ของการเลื่อน → date หรือ None (ห้ามเดา: ไม่เจอสัญญาณชัด = None)
    t = text or ''
    if 'มะรืน' in t:
        return (now + timedelta(days=2)).date()
    if 'พรุ่งนี้' in t:
        return (now + timedelta(days=1)).date()
    m = re.search(r'วันที่\s*(\d{1,2})', t)
    if m:
        day = int(m.group(1))
        if 1 <= day <= 31:
            try:
                cand = now.date().replace(day=day)
            except ValueError:
                return None
            if cand < now.date():
                # วันที่นั้นของเดือนนี้ผ่านไปแล้ว หมายถึงเดือนหน้า
                y, mo = (now.year + 1, 1) if now.month == 12 else (now.year, now.month + 1)
                try:
                    cand = cand.replace(year=y, month=mo)
                except ValueError:
                    return None
            return cand
    wd = parse_weekday_date(t, now)
    if wd:
        return wd.date()
    # ชื่อวันแบบย่อไม่มีคำว่า "วัน" นำ (เช่น "เลื่อนไปพฤหัส") — parse_weekday_date ไม่รู้จัก
    for name in sorted(RESCHEDULE_WEEKDAY_SHORT, key=len, reverse=True):
        if name in t:
            delta = (RESCHEDULE_WEEKDAY_SHORT[name] - now.weekday()) % 7
            return (now + timedelta(days=delta)).date()
    return None

def parse_reschedule_target_time(text):
    # สกัด "เวลาเป้าหมาย" ถ้าข้อความระบุไว้ → (ชม., นาที) หรือ None (None = ใช้เวลาเดิมของนัด)
    t = text or ''
    m = re.search(r'(\d{1,2})[:.](\d{2})', t)
    if m:
        return int(m.group(1)) % 24, int(m.group(2)) % 60
    for w in ('โมง', 'ทุ่ม'):
        idx = t.find(w)
        if idx >= 0:
            got = parse_clock_segment(t[max(0, idx - 8): idx + len(w) + 4])
            if got:
                return got
    if 'เที่ยง' in t:
        return 12, 0
    return None

def execute_reschedule_draft(key, draft):
    # ลงมือเลื่อนจริง: patch เฉพาะ start/end ของอีเวนต์เดิม (description/แท็กเตือนคงเดิมทั้งหมด)
    try:
        service = get_calendar_service()
        new_start = datetime.fromisoformat(draft['new_start'])
        new_end = datetime.fromisoformat(draft['new_end'])
        service.events().patch(
            calendarId=FAMILY_CALENDAR_ID,
            eventId=draft['event_id'],
            body={'start': {'dateTime': new_start.isoformat(), 'timeZone': 'Asia/Bangkok'},
                  'end': {'dateTime': new_end.isoformat(), 'timeZone': 'Asia/Bangkok'}},
        ).execute()
        write_state_value(key, '')
        return (f"✅ เลื่อนให้แล้วครับ \"{draft['summary']}\" "
                f"→ เป็น {fmt_thai_datetime(new_start)} ครับ")
    except Exception as e:
        print(f"Reschedule patch failed: {e}")
        return "❌ เลื่อนนัดไม่สำเร็จครับ ร่างยังอยู่ ลองพิมพ์ \"ตกลง\" อีกครั้งนะครับ"

def handle_reschedule_flow(event, msg_text, addressed_to_bot, now=None):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่เกี่ยวกับโฟลว์เลื่อนนัด
    # ลำดับเดียวกับโฟลว์ร่างรอบ 21: (ก) มีร่างรออยู่ → ข้อความนี้อาจเป็นคำยืนยัน/ปฏิเสธ
    # (ข) ไม่มีร่าง → ข้อความนี้อาจเป็นข่าวเลื่อนนัดที่ควรเสนอร่าง
    group_id = getattr(event.source, 'group_id', None)
    if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    key = RESCHEDULE_DRAFT_KEY_PREFIX + group_id
    ok, raw = read_state_value(key)
    draft = None
    if ok and raw:
        try:
            draft = json.loads(raw)
        except Exception:
            draft = None
    if draft:
        try:
            expires = datetime.fromisoformat(draft['expires']).astimezone(tz)
        except Exception:
            expires = None
        if expires and now <= expires:
            if draft.get('choices'):
                if is_reject_word(msg_text):
                    write_state_value(key, '')
                    return "รับทราบครับ ไม่ยกเลิกนัดใด ๆ นะครับ นัดยังอยู่ตามเดิมครับ"
                choice = normalize_short(msg_text)
                if choice.isdigit() and 1 <= int(choice) <= len(draft['choices']):
                    picked = draft['choices'][int(choice) - 1]
                    match = {'id': picked['id'], 'summary': picked['summary'],
                             'start_dt': datetime.fromisoformat(picked['start']).astimezone(tz)}
                    return _save_cancel_draft(key, match, now, draft.get('from_text', ''))
                return None
            if is_reject_word(msg_text):
                write_state_value(key, '')
                return f"รับทราบครับ ไม่เลื่อน \"{draft['summary']}\" นะครับ ร่างนี้ทิ้งให้แล้วครับ"
            if normalize_short(msg_text) == 'ตกลง':
                # ถ้าร่างนัดรอบถัดไป (รอบ 21) ก็รออยู่เหมือนกัน ให้โฟลว์นั้นได้สิทธิ์คำว่า
                # "ตกลง" ก่อน (มันถูกเรียกทีหลังใน handle_text_message และร่างของมันเกิดจาก
                # การรายงานงานที่จบแล้วซึ่งเร่งกว่า) — โฟลว์นี้ถอยให้ ไม่แย่งคำยืนยันกัน
                fok, fraw = read_state_value(FOLLOWUP_DRAFT_KEY_PREFIX + group_id)
                if fok and fraw:
                    return None
                return execute_reschedule_draft(key, draft)
            return None  # ข้อความอื่นระหว่างร่างรออยู่ — ไม่เสนอร่างซ้ำ ไม่แย่งบทสนทนา
        write_state_value(key, '')  # ร่างหมดอายุแล้ว — ล้างทิ้งก่อนพิจารณาข้อความนี้ต่อ
    # (ข) เสนอร่างใหม่: เฉพาะข้อความที่ไม่ได้ @ บอท (ถ้า @ บอทมา ใช้โฟลว์คำสั่งเดิมที่มีอยู่)
    if addressed_to_bot:
        return None
    t = msg_text or ''
    if not any(w in t for w in RESCHEDULE_WORDS):
        return None
    # รอบ 29 ข้อ A: ด่าน 'ไหม' ใช้ตัวจับท้ายประโยคตัวเดียวกับ QA (qa_cue_matches) —
    # เคสเดียวกันกับนัดตัดไหม 27 พ.ย. 2569: ข้อความ "นัดตัดไหม เลื่อนเป็น..." เคยโดน
    # ด่านนี้กันเพราะคำว่า ตัดไหม ทั้งที่เป็นการแจ้งเลื่อนจริง ไม่ใช่ประโยคคำถาม
    if qa_cue_matches(t, 'ไหม') or any(q in t for q in ['มั้ย', '?', 'เมื่อไหร่', 'หรือยัง']):
        return None  # ประโยคคำถาม/ชวนคุย ไม่ใช่การแจ้งเลื่อน — กันร่างผีกลางวงคุย
    match = match_reschedule_event(t, now)
    if not match:
        return None
    target_date = parse_reschedule_target_date(t, now)
    if not target_date:
        return None  # ไม่มีวันใหม่ให้เลื่อนไป (เช่น พูดแค่ "ยกเลิกนัด") — โฟลว์นี้ห้ามลบ จึงเงียบ
    base_start, base_end = match['start_dt'], match['end_dt']
    new_time = parse_reschedule_target_time(t)
    hh, mm = new_time if new_time else (base_start.hour, base_start.minute)
    new_start = base_start.replace(year=target_date.year, month=target_date.month,
                                   day=target_date.day, hour=hh, minute=mm,
                                   second=0, microsecond=0)
    if new_start == base_start:
        return None  # เลื่อนแล้วเท่าเดิมเป๊ะ = ไม่ใช่การเลื่อนจริง ไม่ต้องเสนอร่างให้รกกลุ่ม
    new_end = new_start + (base_end - base_start)
    draft = {
        'event_id': match['id'],
        'summary': match['summary'],
        'old_start': base_start.isoformat(),
        'new_start': new_start.isoformat(),
        'new_end': new_end.isoformat(),
        'expires': (now + timedelta(hours=24)).isoformat(),
        'from_text': t[:80],
    }
    if not write_state_value(key, json.dumps(draft, ensure_ascii=False)):
        return None  # จำร่างไม่ได้ = ไม่เสนอ (หลักเดียวกับร่างรอบ 21: ร่างที่บอทจำไม่ได้จะกลายเป็นร่างผี)
    return (f"รับทราบครับ จะเลื่อน \"{match['summary']}\" "
            f"จาก {fmt_thai_datetime(base_start)} → เป็น {fmt_thai_datetime(new_start)}\n"
            f"พิมพ์ \"ตกลง\" เพื่อยืนยัน หรือ \"ไม่เอา\" เพื่อยกเลิกครับ (ร่างนี้หมดอายุใน 24 ชม.)")

# ===== รอบ 26 ข้อ 3: ร่างยืนยัน "การยกเลิกนัด" (ลบอีเวนต์เมื่อมีคนพิมพ์ "ตกลง" เท่านั้น) =====
# เคสต้นทาง 12 พ.ย. 2569: อาหนุ่ยพิมพ์ชวนอากงในกลุ่มว่าจะไปกินติ่มซำ ส. 14 พ.ย. 11:00 น.
# บอทสร้างนัด "อากงไปกินติ่มซำ" ให้ทันทีตั้งแต่คำชวน (ก่อนอากงตอบตกลงด้วยซ้ำ) — เคสนั้นจบดี
# แต่เปิดโปงช่องโหว่: ถ้าหลังจากนั้นใครเปลี่ยนใจพิมพ์ว่า "ไม่ไปแล้ว" บอททำอะไรไม่ได้เลย
# เพราะไฟล์นี้ไม่มีโค้ดลบอีเวนต์เลยสักบรรทัด โฟลว์เลื่อนนัดรอบ 23 ก็เลื่อนได้อย่างเดียว
# (จงใจ "ห้ามลบ" ไว้ตั้งแต่ตอนออกแบบ) และคำตอบ "ไม่ไป/อยู่บ้าน" ของรอบ 24 แค่ปิดคำถาม
# ออกบ้าน ไม่ได้แตะอีเวนต์ — นัดที่ไม่เกิดขึ้นจริงจะค้างในปฏิทินและยังยิงเตือนต่อไปเรื่อย ๆ
# ออกแบบตามแพตเทิร์นร่างของรอบ 21/23/25 เป๊ะ ๆ: "ตรวจจับได้กว้าง แต่ลงมือต้องมีคนยืนยัน" —
# (1) ประตูคำ deterministic: มีคำว่า ไม่ไป/ไม่ได้ไป/ยกเลิกนัด และไม่ใช่ประโยคคำถาม
#     และไม่ได้ @ บอท (วางหลังโฟลว์เลื่อนนัดในขั้น 0.985: ข้อความ "ยกเลิกนัด" ที่มีวันใหม่
#     ให้โฟลว์เลื่อนตีความเป็นการเลื่อนก่อนเสมอ โฟลว์นี้รับเฉพาะที่เหลือ)
# (2) จับคู่กับอีเวนต์ใน 7 วันข้างหน้าด้วยวิธีสตริงร่วม ≥4 ตัวอักษรตัวเดียวกับโฟลว์เลื่อน
#     (ใช้ match_reschedule_event ร่วมกัน ไม่สร้างตัวจับคู่ชุดที่สอง) — match 0 ตัวหรือ
#     หลายตัว = เงียบสนิท ไม่เสนอร่างมั่ว (คำว่า "ไม่ไป" ในวงคุยทั่วไป เช่น เล่าเรื่องเมื่อวาน
#     จะจับคู่กับนัดในอนาคตไม่ได้อยู่แล้ว เพราะหน้าต่างเริ่มจากวันนี้)
# (3) match ตัวเดียว → เก็บร่างลง bot_state หมดอายุ 24 ชม. แล้วโพสต์ร่างด้วย reply
#     บอกชัดว่าจะ "ลบ" อีเวนต์ไหน — ลบจริงเมื่อมีคนพิมพ์ "ตกลง" เท่านั้น ห้ามลบเงียบเด็ดขาด
#     "ไม่เอา" = ทิ้งร่าง นัดยังอยู่ตามเดิม
# (4) คำว่า "ตกลง" เป็นคำยืนยันร่วมของร่างรอบ 21/23 ด้วย — ถ้าร่างเลื่อนนัดหรือร่างนัด
#     รอบถัดไปค้างอยู่พร้อมกัน โฟลว์นี้ถอยให้ร่างพวกนั้นได้สิทธิ์ก่อน (แบบเดียวกับที่
#     โฟลว์เลื่อนนัดถอยให้ร่างรอบถัดไปในโค้ดของมันเอง) กันลบผิดนัดเพราะคำยืนยันคำเดียว

CANCEL_DRAFT_KEY_PREFIX = "cancel_draft:"
CANCEL_TRIGGER_WORDS = ['ไม่ไป', 'ไม่ได้ไป', 'ยกเลิกนัด', 'เลิกนัด', 'ขอยกเลิก']

def _cancel_target_date(text, now):
    # เคสจริง 28 ธ.ค. 2026: อาหนุ่ย quote ข้อความบอทแล้วพิมพ์ "ยกเลิกนัดพรุ่งนี้"
    # แต่ชื่อนัดจริงคือข้าวซอยบ้านม้งดอยปุย ไม่มีสตริงร่วมกับข้อความเลย ตัวจับคู่เดิมจึงเงียบ
    # และเช้าวันถัดมาบอทยังเตือนนัดที่บ้านยกเลิกกันแล้ว รอบนี้จึงให้วันเป็นตัวชี้เป้าได้
    t = text or ''
    if 'มะรืน' in t:
        return (now + timedelta(days=2)).date()
    if 'พรุ่งนี้' in t:
        return (now + timedelta(days=1)).date()
    if 'วันนี้' in t:
        return now.date()
    return parse_reschedule_target_date(t, now)

def _cancel_events_on_date(target_date, now):
    try:
        service = get_calendar_service()
        day_start = datetime(target_date.year, target_date.month, target_date.day, tzinfo=now.tzinfo)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=(day_start + timedelta(days=1)).isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        hits = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            st = (e.get('start') or {}).get('dateTime')
            en = (e.get('end') or {}).get('dateTime')
            if not summary or not st or not en:
                continue
            if any(x in summary for x in RESCHEDULE_EXCLUDE_SUMMARY):
                continue
            hits.append({'id': e.get('id'), 'summary': summary,
                         'start_dt': datetime.fromisoformat(st).astimezone(now.tzinfo),
                         'end_dt': datetime.fromisoformat(en).astimezone(now.tzinfo)})
        return hits
    except Exception as e:
        print(f"Cancel date match failed: {e}")
        return []

def _save_cancel_draft(key, match, now, from_text):
    draft = {
        'event_id': match['id'],
        'summary': match['summary'],
        'start': match['start_dt'].isoformat(),
        'expires': (now + timedelta(hours=24)).isoformat(),
        'from_text': (from_text or '')[:80],
    }
    if not write_state_value(key, json.dumps(draft, ensure_ascii=False)):
        return None
    return (f"รับทราบครับ เจอนัด \"{match['summary']}\" — {fmt_thai_datetime(match['start_dt'])}\n"
            f"ยืนยันยกเลิกนัดนี้ไหมครับ พิมพ์ \"ตกลง\" บอทจะลบออกจากปฏิทินครอบครัวให้เลย "
            f"ถ้าไม่ใช่ พิมพ์ \"ไม่เอา\" นะครับ (ร่างนี้หมดอายุใน 24 ชม.)")


def execute_cancel_draft(key, draft):
    # ลงมือลบจริง: delete อีเวนต์ออกจากปฏิทินครอบครัว — จุดเดียวในไฟล์นี้ที่ลบอีเวนต์
    # (ก่อนรอบ 26 โค้ดลบไม่มีเลย ผู้ดูแลต้องไปลบเองในแอปปฏิทินแบบเคสนัดซ้ำ 11 พ.ย. 2569)
    try:
        service = get_calendar_service()
        service.events().delete(calendarId=FAMILY_CALENDAR_ID,
                                eventId=draft['event_id']).execute()
        write_state_value(key, '')
        start_txt = ''
        try:
            start_txt = f" ({fmt_thai_datetime(datetime.fromisoformat(draft['start']))})"
        except Exception:
            pass
        return (f"🗑️ ยกเลิกนัดให้แล้วครับ \"{draft['summary']}\"{start_txt} "
                f"— ลบออกจากปฏิทินครอบครัวแล้วครับ")
    except Exception as e:
        print(f"Cancel delete failed: {e}")
        return "❌ ลบนัดไม่สำเร็จครับ ร่างยังอยู่ ลองพิมพ์ \"ตกลง\" อีกครั้งนะครับ"

def handle_cancel_flow(event, msg_text, addressed_to_bot, now=None):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่เกี่ยวกับโฟลว์ยกเลิกนัด
    # ลำดับเดียวกับโฟลว์เลื่อนนัด: (ก) มีร่างรออยู่ → ข้อความนี้อาจเป็นคำยืนยัน/ปฏิเสธ
    # (ข) ไม่มีร่าง → ข้อความนี้อาจเป็นข่าวยกเลิกที่ควรเสนอร่าง
    group_id = getattr(event.source, 'group_id', None)
    if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    key = CANCEL_DRAFT_KEY_PREFIX + group_id
    ok, raw = read_state_value(key)
    draft = None
    if ok and raw:
        try:
            draft = json.loads(raw)
        except Exception:
            draft = None
    if draft:
        try:
            expires = datetime.fromisoformat(draft['expires']).astimezone(tz)
        except Exception:
            expires = None
        if expires and now <= expires:
            if draft.get('choices'):
                if is_reject_word(msg_text):
                    write_state_value(key, '')
                    return "รับทราบครับ ไม่ยกเลิกนัดใด ๆ นะครับ นัดยังอยู่ตามเดิมครับ"
                choice = normalize_short(msg_text)
                if choice.isdigit() and 1 <= int(choice) <= len(draft['choices']):
                    picked = draft['choices'][int(choice) - 1]
                    match = {'id': picked['id'], 'summary': picked['summary'],
                             'start_dt': datetime.fromisoformat(picked['start']).astimezone(tz)}
                    return _save_cancel_draft(key, match, now, draft.get('from_text', ''))
                return None
            if is_reject_word(msg_text):
                write_state_value(key, '')
                return f"รับทราบครับ ไม่ยกเลิก \"{draft['summary']}\" นะครับ นัดยังอยู่ตามเดิมครับ"
            if normalize_short(msg_text) == 'ตกลง':
                # ถ้าร่างเลื่อนนัด (รอบ 23) หรือร่างนัดรอบถัดไป (รอบ 21) ก็ค้างอยู่เหมือนกัน
                # ให้ร่างพวกนั้นได้สิทธิ์คำว่า "ตกลง" ก่อน — โฟลว์เลื่อนถูกเรียกก่อนที่ขั้น 0.98
                # อยู่แล้ว ส่วนร่างรอบถัดไปอยู่ทีหลังที่ขั้น 1.5 โฟลว์นี้จึงต้องเช็กเองและถอยให้
                # ไม่แย่งคำยืนยันกัน (บทเรียนเดียวกับการถอยให้ใน handle_reschedule_flow)
                for other_prefix in (RESCHEDULE_DRAFT_KEY_PREFIX, FOLLOWUP_DRAFT_KEY_PREFIX):
                    ook, oraw = read_state_value(other_prefix + group_id)
                    if ook and oraw:
                        return None
                return execute_cancel_draft(key, draft)
            return None  # ข้อความอื่นระหว่างร่างรออยู่ — ไม่เสนอร่างซ้ำ ไม่แย่งบทสนทนา
        write_state_value(key, '')  # ร่างหมดอายุแล้ว — ล้างทิ้งก่อนพิจารณาข้อความนี้ต่อ
    # (ข) เสนอร่างใหม่: รอบ 52 รับทั้งข้อความแจ้งคนในบ้านและข้อความ @/quote บอท
    # เพราะเคสจริงอาหนุ่ย quote ข้อความนัดของบอทแล้วพิมพ์ "ยกเลิกนัดพรุ่งนี้" ตรง ๆ
    t = msg_text or ''
    if not any(w in t for w in CANCEL_TRIGGER_WORDS):
        return None
    if any(q in t for q in ['ไหม', 'มั้ย', '?', 'เมื่อไหร่', 'หรือยัง']):
        return None  # ประโยคคำถาม/ชวนคุย ไม่ใช่การแจ้งยกเลิก — กันร่างผีกลางวงคุย
    match = match_reschedule_event(t, now)
    if match:
        return _save_cancel_draft(key, match, now, t)
    target_date = _cancel_target_date(t, now)
    if not target_date:
        return None
    hits = _cancel_events_on_date(target_date, now)
    if len(hits) == 1:
        return _save_cancel_draft(key, hits[0], now, t)
    if len(hits) > 1:
        draft = {
            'choices': [{'id': h['id'], 'summary': h['summary'],
                         'start': h['start_dt'].isoformat()} for h in hits],
            'expires': (now + timedelta(hours=24)).isoformat(),
            'from_text': t[:80],
        }
        if not write_state_value(key, json.dumps(draft, ensure_ascii=False)):
            return None
        lines = [f"วันนั้นมีหลายนัดครับ จะยกเลิกนัดไหน พิมพ์เลขได้เลย"]
        for i, h in enumerate(hits, 1):
            lines.append(f"{i}. {h['summary']} — {fmt_thai_datetime(h['start_dt'])}")
        lines.append('เลือกเลขแล้วบอทจะถามยืนยันอีกครั้งก่อนลบครับ ถ้าไม่ยกเลิกพิมพ์ "ไม่เอา"')
        return "\n".join(lines)
    return None

# ===== รอบ 25 ข้อ 2: ด่านกัน "นัดซ้ำ" ก่อนสร้างนัดจริง (ร่างยืนยัน "ใช่"/"แยก") =====
# เคสจริงเช้า 11 พ.ย. 2569: บอทยิงเตือนล่วงหน้า 1 วันของนัดเดิม "พาอากงไปนัดหมายทางการแพทย์"
# พฤ. 12 พ.ย. 09:30 ตามปกติ (ใน description ของนัดเดิมมี "🚗 เวลาออกบ้าน: 07:00 น." จดไว้
# อยู่แล้ว) อาหนุ่ยเห็นเตือนแล้วถามอากงในกลุ่มว่า "@เชฟเทียน พรุ่งนี้ล้อหมุน 7.00 น.
# แม่นก่อครับ" อากงตอบยืนยันว่า "ล้อหมุน 07.00 12 พย 69 เจาะเลือดครับ" — เป็นการคุยกัน
# เรื่อง "นัดเดิม" ล้วน ๆ แต่ตัวแยกนัด (Gemini) มองคำตอบของอากงเป็นนัดใหม่
# (is_appointment=True) บอทจึงสร้างอีเวนต์ "ล้อหมุนไปเจาะเลือด" 12 พ.ย. 07:00 ซ้ำกับ
# นัดเดิม แถมยิงเตือนล่วงหน้า 1 วันของอีเวนต์ใหม่เข้ากลุ่มทันที (เผาโควตา push กลุ่ม —
# เดือนนี้ใช้ไปแล้ว 154/300) ผู้ดูแลต้องลบอีเวนต์ซ้ำออกจากปฏิทินเองในเช้านั้น
# บทเรียน: ข้อความที่ผ่านประตูตัวแยกนัดมาเป็น "นัดหมาย" ไม่ได้แปลว่าเป็น "นัดใหม่" เสมอไป
# โดยเฉพาะข้อความที่เกิดจากบทสนทนาต่อเนื่องจากเตือนที่บอทเพิ่งยิงเอง (คนในบ้านแค่นัดแนะ
# เวลาออกบ้านกัน ไม่ได้สั่งนัดเพิ่ม)
# ออกแบบตามหลักเดียวกับร่างรอบ 21/23 — "โค้ด deterministic สงสัยได้ แต่ลงมือต้องมีคนยืนยัน":
# (1) ก่อนสร้างนัดจริง เช็กอีเวนต์ที่มีอยู่ของ "วันเดียวกันเท่านั้น" เข้าเงื่อนไขใดเงื่อนไขหนึ่ง
#     ถือว่าน่าสงสัยว่าซ้ำ: (ก) เวลาเริ่มนัดใหม่ตรงกับเวลาออกบ้านที่จดไว้ใน description ของ
#     อีเวนต์เดิม (ข) ช่วงเวลาเริ่ม–จบของนัดใหม่ทับซ้อนกับอีเวนต์เดิม (ค) ชื่อของนัดใหม่มี
#     สตริงร่วม ≥4 ตัวอักษรกับชื่ออีเวนต์เดิม (วิธีเดียวกับที่รอบ 23 ใช้จับคู่เลื่อนนัด)
#     ข้ามงานประจำที่ตัวเตือนจัดการแยกอยู่แล้ว (เปิดไฟ/วันพระ/น้ำดื่ม — ชุดเดียวกับรอบ 23)
# (2) น่าสงสัย → ห้ามสร้าง ให้โพสต์ร่างถามยืนยันเข้ากลุ่มด้วย reply (ไม่ใช้ push กันเผาโควตา
#     ซ้ำรอยเคสต้นเหตุ): พิมพ์ "ใช่" = นัดเดียวกัน ไม่ต้องสร้างซ้ำ / พิมพ์ "แยก" = คนละนัด
#     ให้สร้างเลย — จงใจใช้คำยืนยันคนละชุดกับ "ตกลง"/"ไม่เอา" ของร่างรอบ 21/23 กันหลายร่าง
#     แย่งคำเดียวกัน (รอบ 23 เคยต้องเขียนกฎถอยให้กันมาแล้ว)
# (3) ร่าง (payload นัดใหม่ครบชุด + อีเวนต์เดิมที่จับคู่ + เวลาหมดอายุ) เก็บลง bot_state
#     คีย์แยกตามกลุ่ม หมดอายุ 24 ชม. ตามธรรมเนียมร่างของรอบ 23 — ไม่มีใครตอบ ร่างหมดอายุ
#     ไปเองและไม่มีอะไรถูกสร้าง (ค่าเริ่มต้นปลอดภัย: นัดที่หายเพราะร่างหมดอายุ คนสั่งพิมพ์
#     สั่งใหม่ได้ แต่นัดซ้ำที่สร้างไปแล้วเผาโควตาและต้องมีคนมาลบทีหลังแบบเคสต้นเหตุ)
# ขอบเขตที่จงใจไม่ทำ: นัดทำซ้ำ (recurrence) ไม่เข้าด่านนี้ เพราะอีเวนต์แรกของชุดทำซ้ำ
# เทียบกับอีเวนต์วันเดียวกันแบบตรงตัวไม่ได้และกิจวัตรประจำไม่ใช่นัดที่สมาชิกจะคุยซ้ำแบบเคสนี้

def create_calendar_appointment(event, summary, start_time, reminder_list, recurrence, recurrence_days, source_text):
    # สร้างนัดจริง + ประกอบข้อความยืนยันที่จะ reply — แยกออกมาจากขั้น 1 ของ
    # handle_text_message ในรอบ 25 เพราะมีผู้ใช้รายที่สองคือคำตอบ "แยก" ของร่างกันนัดซ้ำ
    # ซึ่งต้องสร้างนัดจาก payload ในร่างผ่านเส้นทางเดียวกันเป๊ะ ๆ (ข้อความยืนยันโชว์เวลา
    # แบบมนุษย์ของรอบ 23 ข้อ 1 + กฎ "บอกเวลาออกบ้านมาแล้วจดเลย/ไม่บอกให้ถาม" ของรอบ 21/7)
    # ถ้าสองเส้นทางแยกกันเขียน ข้อความยืนยันกับพฤติกรรมท้ายนัดจะค่อย ๆ ไม่ตรงกัน
    # คืน (สำเร็จไหม, ข้อความที่จะ reply) — ล้มเหลวก็คืนข้อความ error ให้ผู้เรียก reply ต่อ
    res = add_to_calendar(summary, start_time, reminder_list, recurrence, recurrence_days)
    if not res:
        return False, "❌ เกิดข้อผิดพลาดในการบันทึกปฏิทิน"
    LAST_EVENT['scope'] = qa_scope(event)
    # รอบ 29 ข้อ E: นัดที่สร้างจากข้อความก็เข้ากฎยืนพื้นเหมือนนัดจากใบนัด — สร้างงาน
    # ล่วงหน้า (เช่น ใบส่งตัว) ให้ตรงนี้ แล้วแนบบรรทัดแจ้งท้าย reply_text ตอนจบฟังก์ชัน
    errand_note = None
    if not recurrence:
        errand_note = apply_advance_errand_rules(summary, start_time, source_text)

    def fmt_lead(m):
        if m >= 1440 and m % 1440 == 0:
            return f"{m // 1440} วัน"
        if m >= 60 and m % 60 == 0:
            return f"{m // 60} ชั่วโมง"
        return f"{m} นาที"
    lead_text = ", ".join(fmt_lead(m) for m in reminder_list)
    recur_labels = {'DAILY': 'ทุกวัน', 'WEEKLY': 'ทุกสัปดาห์', 'MONTHLY': 'ทุกเดือน', 'YEARLY': 'ทุกปี'}
    recur_text = f"\n🔁 ทำซ้ำ: {recur_labels.get(recurrence, recurrence)}" if recurrence else ""
    # รอบ 23 ข้อ 1: ข้อความยืนยันนัดเดิมโชว์เวลาเริ่มเป็น ISO ดิบตรง ๆ
    # เช่น "2026-11-10T09:30:00" — เคสต้นเหตุคือนัดช่างตัดต้นไม้
    # อ. 10 พ.ย. 2569 ที่สมาชิกเห็นแล้วอ่านไม่ออกว่านัดวันไหนกี่โมง
    # จึงแปลงเป็นรูปแบบไทยอ่านง่ายด้วย helper เดิมของไฟล์ (fmt_thai_datetime)
    # แปลงไม่ได้ (รูปแบบเวลาเพี้ยนจาก AI) ให้ถอยไปโชว์ค่าดิบตามเดิม ไม่ให้โฟลว์พัง
    try:
        start_human = fmt_thai_datetime(datetime.fromisoformat(start_time))
    except Exception:
        start_human = start_time
    reply_text = (
        f"📅 **บันทึกนัดหมายลงปฏิทินครอบครัวสำเร็จ!**\n"
        f"📌 หัวข้อ: {summary}\n"
        f"⏰ เริ่ม: {start_human}\n"
        f"🔔 แจ้งเตือนล่วงหน้า: {lead_text}"
        f"{recur_text}"
    )
    stated_dep = extract_stated_departure(source_text)
    if stated_dep and not recurrence:
        # รอบ 21: ผู้สั่งบอกเวลาออกบ้านมาในข้อความเดียวกันแล้ว (เช่น "ล้อหมุน 9.50 น.")
        # ไม่ถามซ้ำ — จดเวลาออกบ้านลงนัดที่เพิ่งสร้างให้เลย (เคสจริง 6 พ.ย. 2569:
        # บอทถามซ้ำทั้งที่อาหนุ่ยบอกแล้ว จนไม่มีใครตอบคำถามนั้น)
        hh, mm = stated_dep
        if LAST_EVENT.get('event_id') and record_departure_on_event(LAST_EVENT['event_id'], hh, mm):
            reply_text += f"\n🚗 เวลาออกบ้าน: {hh:02d}:{mm:02d} น. (ตามที่แจ้งไว้ในข้อความ จดลงนัดให้แล้วครับ)"
        elif should_ask_departure(summary, source_text, recurrence):
            # จดลงนัดไม่สำเร็จ (เช่น ปฏิทินตอบช้า) — กลับไปถามตามโฟลว์เดิมดีกว่าปล่อยเงียบ
            remember_departure_question(summary, qa_scope(event))
            reply_text += f"\n{DEPARTURE_QUESTION}"
    elif should_ask_departure(summary, source_text, recurrence):
        remember_departure_question(summary, qa_scope(event))
        reply_text += f"\n{DEPARTURE_QUESTION}"
    if errand_note:
        reply_text += f"\n{errand_note}"
    # รอบ 29 ข้อ E: นัดที่ไม่ได้ถามออกบ้านต่อ (ผู้สั่งบอกเวลาออกบ้านมาแล้ว/ไม่เข้า
    # เงื่อนไขถาม) ให้เริ่มเช็กลิสต์ถามขั้นตอนพิเศษ/เงื่อนไขผูกนัดอื่นต่อท้ายข้อความ
    # ยืนยันเลย — ส่วนนัดที่ถามออกบ้านไว้ เช็กลิสต์จะเริ่มเมื่อสมาชิกตอบคำถามนั้นจบ
    # (ใน handle_departure_answer) จะได้ไม่ถามสองชุดซ้อนกัน
    if not recurrence and not PENDING_DEPARTURE.get('event_id'):
        reply_text = _start_appt_checklist(qa_scope(event), LAST_EVENT.get('event_id'), reply_text)
    return True, reply_text

DUP_GUARD_DRAFT_KEY_PREFIX = "dup_guard_draft:"
DUP_GUARD_SAME_WORDS = {'ใช่', 'นัดเดียวกัน'}
DUP_GUARD_DIFF_WORDS = {'แยก', 'คนละนัด'}

def parse_recorded_departure(description):
    # อ่านเวลาออกบ้านที่จดไว้ใน description ของอีเวนต์ (รูปแบบ "🚗 เวลาออกบ้าน: HH:MM น."
    # ที่ record_departure_on_event เขียนให้ทุกโฟลว์) → (ชม., นาที) หรือ None
    m = re.search(r'เวลาออกบ้าน:\s*(\d{1,2}):(\d{2})', description or '')
    if not m:
        return None
    return int(m.group(1)) % 24, int(m.group(2)) % 60

def fetch_events_on_day(day):
    # ดึงอีเวนต์แบบมีเวลาของวันนั้นทั้งวัน → list ของ dict (id/summary/start_dt/end_dt/description)
    # โครงเดียวกับ fetch_recent_service_event (รอบ 21) แต่ระบุวันใดก็ได้และไม่กรองเฉพาะ
    # อีเวนต์ที่จบแล้ว เพราะด่านนี้ต้องเห็นอีเวนต์ทั้งวันของวันที่นัดใหม่จะลง (รวมที่ยังไม่เริ่ม)
    try:
        service = get_calendar_service()
        tz = pytz.timezone('Asia/Bangkok')
        day_start = tz.localize(datetime(day.year, day.month, day.day))
        day_end = day_start + timedelta(days=1)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        out = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            s = (e.get('start') or {}).get('dateTime')
            en = (e.get('end') or {}).get('dateTime')
            if not summary or not s or not en:
                continue  # ข้ามอีเวนต์ทั้งวัน/ไม่มีเวลา เทียบเวลาไม่ได้
            out.append({'id': e.get('id'), 'summary': summary,
                        'start_dt': datetime.fromisoformat(s).astimezone(tz),
                        'end_dt': datetime.fromisoformat(en).astimezone(tz),
                        'description': e.get('description', '') or ''})
        return out
    except Exception as e:
        print(f"Duplicate guard day-events fetch failed: {e}")
        return []

def fetch_allday_events_on_day(day):
    # ดึงอีเวนต์ "แบบทั้งวัน" ของวันที่ระบุ → list ของ dict (id/summary/date/description)
    # รอบ 30 ข้อ 3: fetch_events_on_day ข้ามอีเวนต์ทั้งวันทั้งหมด (เทียบเวลาไม่ได้) —
    # เคส 1 ธ.ค. 2569 นัด Bone Scan ของอากงอยู่ในปฏิทินเป็นอีเวนต์ทั้งวัน พอรูปใบนัด
    # ใบเดียวกันเข้ามา ด่านกันซ้ำมองไม่เห็นนัดเดิมเลย บอทเสนอร่างซ้ำโดยไม่มีคำเตือน
    # (นายต้องสังเกตเองแล้วพิมพ์ "ไม่เอา") อีเวนต์ทั้งวันเทียบด้วย "วันเดียวกัน" แทนเวลา
    try:
        service = get_calendar_service()
        tz = pytz.timezone('Asia/Bangkok')
        day_start = tz.localize(datetime(day.year, day.month, day.day))
        day_end = day_start + timedelta(days=1)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        out = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            s = (e.get('start') or {}).get('date')
            if not summary or not s:
                continue  # เอาเฉพาะอีเวนต์ทั้งวัน (start เป็น date) — แบบมีเวลาเป็นงานของ fetch_events_on_day
            try:
                d = datetime.strptime(s, '%Y-%m-%d').date()
            except Exception:
                continue
            if d != day:
                continue
            out.append({'id': e.get('id'), 'summary': summary,
                        'date': d, 'description': e.get('description', '') or ''})
        return out
    except Exception as e:
        print(f"Duplicate guard all-day fetch failed: {e}")
        return []

def find_suspected_duplicate(summary, start_time, recurrence):
    # ตัวตัดสินของด่านกันซ้ำ: คืน dict อีเวนต์เดิมที่ "น่าสงสัยว่าซ้ำ" พร้อมเหตุผล
    # ('departure'/'overlap'/'keyword') และเวลาออกบ้านที่จดไว้ (ถ้ามี) หรือ None
    # เช็ก (ก)→(ข)→(ค) จากสัญญาณเฉพาะเจาะจงสุดไปกว้างสุด ตัวที่ match ชั้นก่อนชนะ —
    # ข้อความร่างจะได้ชี้อีเวนต์เดิมตัวที่น่าเป็นตัวเดียวกันที่สุดให้คนตัดสิน
    if recurrence:
        return None  # นัดทำซ้ำไม่เข้าด่านนี้ (ดูคอมเมนต์หัวส่วน)
    tz = pytz.timezone('Asia/Bangkok')
    try:
        new_start = tz.localize(datetime.strptime(start_time, '%Y-%m-%dT%H:%M:%S'))
    except Exception:
        try:
            new_start = datetime.fromisoformat(start_time).astimezone(tz)
        except Exception:
            return None  # เวลาเพี้ยนจนอ่านไม่ออก — ไม่เดา ปล่อยไหลไปสร้างตามปกติ
    new_end = new_start + timedelta(hours=1)  # ระยะเวลานัดใหม่ตามค่าเริ่มต้นของ add_to_calendar
    candidates = [e for e in fetch_events_on_day(new_start.date())
                  if not any(x in e['summary'] for x in RESCHEDULE_EXCLUDE_SUMMARY)]
    # รอบ 30 ข้อ 3: ไม่ return เร็วเมื่อไม่มีอีเวนต์แบบมีเวลา — ต้องไหลต่อไปเช็ก
    # อีเวนต์ "ทั้งวัน" ในข้อ (ง) ข้างล่างด้วย (เคส Bone Scan 1 ธ.ค. 2569: วันนั้น
    # อีเวนต์เดิมเป็นแบบทั้งวัน ด่านเดิมเลยมองไม่เห็นอะไรเลยทั้งวัน)
    match, reason = None, None
    # (ก) เวลาเริ่มนัดใหม่ตรงกับเวลาออกบ้านที่จดไว้ของอีเวนต์เดิม — สัญญาณของเคสต้นเหตุเป๊ะ ๆ
    # (อากงตอบเวลาล้อหมุนของนัดเดิม ตัวแยกนัดเอาเวลานั้นมาเป็นเวลาเริ่มของ "นัดใหม่")
    for e in candidates:
        dep = parse_recorded_departure(e['description'])
        if dep and e['start_dt'].replace(hour=dep[0], minute=dep[1], second=0, microsecond=0) == new_start:
            match, reason = e, 'departure'
            break
    # (ข) ช่วงเวลาของนัดใหม่ทับซ้อนกับอีเวนต์เดิมวันนั้น
    if match is None:
        for e in candidates:
            if new_start < e['end_dt'] and e['start_dt'] < new_end:
                match, reason = e, 'overlap'
                break
    # (ค) ชื่อมีสตริงร่วม ≥4 ตัวอักษร — สัญญาณอ่อนแบบเดียวกับร่างเลื่อนนัดรอบ 23
    # (ความปลอดภัยจริงอยู่ที่ร่าง + คนพิมพ์ยืนยัน ไม่ใช่ที่เกณฑ์นี้)
    if match is None:
        flat_new = (summary or '').replace(' ', '')
        for e in candidates:
            if _longest_common_substring_len(flat_new, e['summary'].replace(' ', '')) >= 4:
                match, reason = e, 'keyword'
                break
    # (ง) รอบ 30 ข้อ 3: อีเวนต์ "ทั้งวัน" วันเดียวกัน — fetch_events_on_day มองไม่เห็น
    # อีเวนต์ทั้งวันเลย (เคส Bone Scan อากง 1 ธ.ค. 2569) เกณฑ์จับคู่: ชื่อมีสตริงร่วม
    # ≥4 ตัวอักษรแบบข้อ (ค) หรือ "เป็นนัด รพ. ทั้งคู่" (ใบนัดใบเดียวกันที่ลงไว้แบบ
    # ทั้งวันอาจใช้ชื่อคนละภาษา/คนละสำนวน เช่น "นัด nuclear" กับ "เวชศาสตร์นิวเคลียร์"
    # สตริงร่วมไม่มีทางถึงเกณฑ์) — ความปลอดภัยจริงยังอยู่ที่ร่าง + คนพิมพ์ยืนยันเหมือนเดิม
    if match is None:
        flat_new = (summary or '').replace(' ', '')
        for e in fetch_allday_events_on_day(new_start.date()):
            if any(x in e['summary'] for x in RESCHEDULE_EXCLUDE_SUMMARY):
                continue
            same_topic = _longest_common_substring_len(flat_new, e['summary'].replace(' ', '')) >= 4
            both_hospital = (is_hospital_appointment(summary)
                             and is_hospital_appointment(e['summary'], e['description']))
            if same_topic or both_hospital:
                day0 = tz.localize(datetime(e['date'].year, e['date'].month, e['date'].day))
                return {'id': e['id'], 'summary': e['summary'],
                        'start_dt': day0, 'end_dt': day0 + timedelta(days=1),
                        'reason': 'allday', 'departure': None, 'all_day': True}
    if match is None:
        return None
    dep = parse_recorded_departure(match['description'])
    return {'id': match['id'], 'summary': match['summary'],
            'start_dt': match['start_dt'], 'end_dt': match['end_dt'],
            'reason': reason,
            'departure': f"{dep[0]:02d}:{dep[1]:02d}" if dep else None}

def propose_duplicate_draft(event, summary, start_time, reminder_list, recurrence, recurrence_days, source_text, match, now=None):
    # เก็บร่างลง bot_state แล้วคืนข้อความร่างให้ผู้เรียกส่งด้วย reply — คืน None ถ้าจำร่าง
    # ไม่ได้ (ชีตเขียนไม่สำเร็จ): ร่างที่บอทจำไม่ได้ห้ามเสนอ เพราะตอนสมาชิกตอบ "ใช่"/"แยก"
    # บอทจะไม่รู้ว่าพูดถึงนัดไหน กลายเป็นคำตอบลอย ๆ — หลักเดียวกับร่างรอบ 21/23
    group_id = getattr(event.source, 'group_id', None)
    if not group_id:
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    draft = {
        'summary': summary,
        'start_time': start_time,
        'reminder_minutes': [int(m) for m in reminder_list],
        'recurrence': recurrence,
        'recurrence_days': recurrence_days or [],
        'existing_id': match['id'],
        'existing_summary': match['summary'],
        'existing_start': match['start_dt'].isoformat(),
        'reason': match['reason'],
        'expires': (now + timedelta(hours=24)).isoformat(),
        'from_text': (source_text or '')[:200],
    }
    key = DUP_GUARD_DRAFT_KEY_PREFIX + group_id
    if not write_state_value(key, json.dumps(draft, ensure_ascii=False)):
        print(f"Duplicate guard: draft store failed for '{summary}' — falling back to direct create")
        return None
    print(f"Duplicate guard: suspected '{summary}' ({start_time}) duplicates existing "
          f"{match['id']} '{match['summary']}' by {match['reason']} — draft posted, no event created")
    try:
        new_human = fmt_thai_datetime(datetime.fromisoformat(start_time))
    except Exception:
        new_human = start_time
    dep_part = f" (ออกบ้าน {match['departure']} น.)" if match.get('departure') else ""
    return (f"⚠️ เดี๋ยวก่อนครับ นัดนี้ดูเหมือนจะซ้ำกับนัดที่มีอยู่แล้วครับ\n"
            f"📌 นัดใหม่: \"{summary}\" — {new_human}\n"
            f"📌 นัดเดิม: \"{match['summary']}\" — {fmt_thai_date(match['start_dt']) if match.get('all_day') else fmt_thai_datetime(match['start_dt'])}{dep_part}\n"
            f"ถ้าเป็นนัดเดียวกัน พิมพ์ \"ใช่\" ครับ บอทจะไม่สร้างซ้ำให้\n"
            f"ถ้าคนละนัดกัน พิมพ์ \"แยก\" บอทจะสร้างนัดใหม่ให้เลยครับ (ร่างนี้หมดอายุใน 24 ชม.)")

def handle_duplicate_draft_answer(event, msg_text, now=None):
    # ตัวจัดการคำตอบของร่างกันนัดซ้ำ (เรียกที่ขั้น 0.99 ใน handle_text_message) —
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่ใช่คำตอบของร่างที่ค้างอยู่
    # รับเฉพาะ "ใช่"/"นัดเดียวกัน" (ทิ้งร่าง ไม่สร้างอะไร) กับ "แยก"/"คนละนัด" (สร้างจาก
    # payload ในร่างผ่าน create_calendar_appointment เส้นทางเดียวกับนัดปกติ) เท่านั้น
    # ห้ามแตะ "ตกลง"/"ไม่เอา" ซึ่งเป็นของร่างรอบ 21/23 เด็ดขาด และข้อความอื่นที่เข้ามา
    # ระหว่างร่างค้างอยู่ให้คืน None ปล่อยไหลไปประมวลผลปกติโดยร่างยังอยู่เหมือนเดิม
    group_id = getattr(event.source, 'group_id', None)
    if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    key = DUP_GUARD_DRAFT_KEY_PREFIX + group_id
    ok, raw = read_state_value(key)
    if not ok or not raw:
        return None
    try:
        draft = json.loads(raw)
    except Exception:
        return None
    try:
        expires = datetime.fromisoformat(draft['expires']).astimezone(tz)
    except Exception:
        expires = None
    if not expires or now > expires:
        # ร่างหมดอายุแล้ว — ล้างทิ้งและคืน None: คำว่า "ใช่"/"แยก" หลังจากนี้คือบทสนทนา
        # ปกติ ไม่มีความหมายพิเศษอีก (กันเคสคนคุยกันว่า "ใช่" ในเรื่องอื่นแล้วบอทโผล่มาตอบ)
        write_state_value(key, '')
        print(f"Duplicate guard: draft expired and cleared (was '{draft.get('summary')}' "
              f"vs existing {draft.get('existing_id')})")
        return None
    n = normalize_short(msg_text)
    if n in DUP_GUARD_SAME_WORDS:
        write_state_value(key, '')
        print(f"Duplicate guard: answered same ('{n}') for '{draft.get('summary')}' "
              f"vs {draft.get('existing_id')} — nothing created")
        return (f"รับทราบครับ เป็นนัดเดียวกับ \"{draft.get('existing_summary', 'นัดเดิม')}\" "
                f"อยู่แล้ว ไม่สร้างซ้ำให้นะครับ")
    if n in DUP_GUARD_DIFF_WORDS:
        created, reply_text = create_calendar_appointment(
            event, draft['summary'], draft['start_time'],
            draft.get('reminder_minutes') or [30],
            draft.get('recurrence'), draft.get('recurrence_days') or [],
            draft.get('from_text', ''))
        if created:
            write_state_value(key, '')
            print(f"Duplicate guard: answered separate ('{n}') — created '{draft.get('summary')}' from draft")
            return reply_text
        # สร้างไม่สำเร็จ: เก็บร่างไว้ให้ลองพิมพ์ "แยก" ซ้ำได้ (แบบเดียวกับร่างรอบ 21/23)
        print(f"Duplicate guard: create-from-draft failed for '{draft.get('summary')}' — draft kept")
        return "❌ สร้างนัดไม่สำเร็จครับ ร่างยังอยู่ ลองพิมพ์ \"แยก\" อีกครั้งนะครับ"
    return None

def parse_calendar_intent(text):
    if not gemini_client:
        return None
    now_thai_str = datetime.now(pytz.timezone('Asia/Bangkok')).strftime('%Y-%m-%d %H:%M:%S')
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=f"""
วิเคราะห์ข้อความนี้อย่างละเอียดว่าเป็น "คำสั่งหรือความต้องการให้นัดหมาย/บันทึกปฏิทินอย่างแท้จริง" หรือไม่: "{text}"

เวลาปัจจุบัน (ไทย): {now_thai_str} — ใช้เป็นจุดอ้างอิงแปลงคำว่า วันนี้/คืนนี้/พรุ่งนี้/มะรืนนี้ ให้เป็นวันที่จริง

กฎเหล็กขั้นเด็ดขาดในการตัดสินใจ (is_calendar ต้องเป็น true ก็ต่อเมื่อผ่านทุกข้อ):
1. ข้อความต้องระบุทั้ง "วัน" และ "เวลาที่เจาะจง" อย่างชัดเจน (ถ้าไม่มีเวลาที่เจาะจง ห้ามเดา ให้ตอบ false ทันที)
2. ข้อความนั้นต้องมีบริบทเชิง "การนัดหมาย, กำหนดการทางการ, หรือคำสั่งให้เตือน"
3. หากเป็นการพิมพ์พูดคุยสนทนาทั่วไป เล่าเรื่อง หรือแค่บอกแผนลอย ๆ โดยไม่มีคำสั่งใด ๆ ให้ถือว่าไม่ใช่ (is_calendar: false ทันที)

ข้อยกเว้นสำคัญ (ใช้แทนกฎข้อ 3): ถ้าข้อความมี "คำสั่งชัด" เช่น นัดหมาย / ตั้งเตือน / แจ้งเตือน / บันทึกนัด / เตือนด้วย ประกอบกับเวลาที่เจาะจงตามข้อ 1 ให้ถือว่าเป็นนัดหมายทันที (is_calendar: true) ไม่ว่ากิจกรรมจะเป็นเรื่องส่วนตัวหรือกิจวัตรประจำวันใด ๆ ก็ตาม เช่น เตรียมเข้านอน, ทานยา, ออกกำลังกาย เพราะผู้ใช้ตั้งใจสั่งให้ระบบเตือน

กติกาเรื่องเวลาเตือน (reminder_minutes — ตอบเป็นรายการตัวเลขหน่วยนาทีเสมอ):
- ไม่ระบุเวลาเตือนเลย ให้ใช้ [30]
- ระบุครั้งเดียว เช่น "เตือนก่อน 15 นาที" = [15], "เตือนก่อน 1 ชั่วโมง" = [60], "เตือนล่วงหน้า 1 วัน" = [1440]
- ระบุหลายครั้ง เช่น "เตือนล่วงหน้า 1 วัน และก่อน 30 นาที" ให้ใช้ [1440, 30] (สูงสุด 5 ค่า เรียงจากมากไปน้อย)

กติกาเรื่องชื่อคนในครอบครัว: {ALIAS_RULE_FOR_AI}

กติกาเรื่องการทำซ้ำ (recurrence):
- ไม่ทำซ้ำ ให้ใช้ null
- "ทุกวัน" = "DAILY", "ทุกสัปดาห์" = "WEEKLY", "ทุกเดือน" = "MONTHLY", "ทุกปี" (เช่น วันเกิด วันครบรอบ) = "YEARLY"
- ถ้าแบบรายสัปดาห์ระบุวัน เช่น "ทุกวันจันทร์กับพฤหัส" ให้ใส่ recurrence_days เป็น ["MO", "TH"] (จันทร์=MO, อังคาร=TU, พุธ=WE, พฤหัส=TH, ศุกร์=FR, เสาร์=SA, อาทิตย์=SU) ถ้าไม่ระบุให้เว้นเป็น []

ตอบกลับในรูปแบบ JSON เท่านั้น:
{{
  "is_calendar": true/false,
  "summary": "หัวข้อเรื่อง",
  "start_time": "YYYY-MM-DDTHH:MM:SS",
  "reminder_minutes": [30],
  "recurrence": null,
  "recurrence_days": []
}}
""",
            )
            text_resp = response.text.strip()
            if text_resp.startswith("```json"):
                text_resp = text_resp[7:-3].strip()
            return json.loads(text_resp)
        except Exception as e:
            print(f"Calendar intent parse attempt {attempt+1} error: {e}")
            time.sleep(gemini_retry_delay(attempt, e))
    return None

def add_to_calendar(summary, start_time_str, reminder_minutes_list=None, recurrence=None, recurrence_days=None, description_extra=None, end_time_str=None):
    try:
        service = get_calendar_service()
        tz = pytz.timezone('Asia/Bangkok')
        start_dt = tz.localize(datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M:%S'))
        # รอบ 45: end_time_str ให้อีเวนต์ครอบหลายวันได้ (ประกาศนอนค้าง: เริ่มเช้าวันไป
        # จบเที่ยงวันกลับ สรุปเช้าวันกลับยังเห็นอีเวนต์นี้อยู่) ไม่ส่งมา = 1 ชม. เดิม
        end_dt = (tz.localize(datetime.strptime(end_time_str, '%Y-%m-%dT%H:%M:%S'))
                  if end_time_str else start_dt + timedelta(hours=1))

        if not reminder_minutes_list:
            reminder_minutes_list = [30]
        # รองรับกรณีโมเดลส่งมาเป็นตัวเลขเดี่ยวแทนรายการ
        if isinstance(reminder_minutes_list, (int, float)):
            reminder_minutes_list = [int(reminder_minutes_list)]
        overrides = [{'method': 'popup', 'minutes': int(m)} for m in reminder_minutes_list[:5]]

        event = {
            'summary': summary,
            # รอบ 41: description_extra คือแท็กของโฟลว์ประกาศตาราง
            # ([announce-personal:<userId>] / [announce-group]) วางก่อนเครื่องหมาย
            # [remind:...] ให้ตัวเตือนอ่านปลายทางจาก description ได้เหมือนนัดส่วนตัว
            'description': ((description_extra + '\n') if description_extra else '')
                           + remind_marker([int(m) for m in reminder_minutes_list[:5]]),
            'start': {'dateTime': start_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
            'end': {'dateTime': end_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
            'reminders': {
                'useDefault': False,
                'overrides': overrides,
            },
        }

        # การทำซ้ำแบบ Google Calendar (RRULE) — รายวัน/สัปดาห์/เดือน/ปี
        if recurrence:
            rrule = f"RRULE:FREQ={recurrence}"
            if recurrence == 'WEEKLY' and recurrence_days:
                rrule += ";BYDAY=" + ",".join(recurrence_days)
            event['recurrence'] = [rrule]

        event_result = service.events().insert(calendarId=FAMILY_CALENDAR_ID, body=event).execute()
        # จำนัดล่าสุดไว้ให้คำสั่งต่อเนื่อง "เพิ่มแจ้งเตือน..." (scope จะถูกผูกโดยผู้เรียกใน handle_text_message)
        LAST_EVENT['event_id'] = event_result.get('id')
        LAST_EVENT['summary'] = summary
        LAST_EVENT['start_time'] = start_time_str
        LAST_EVENT['reminders'] = [int(m) for m in reminder_minutes_list[:5]]
        LAST_EVENT['scope'] = None
        LAST_EVENT['expires'] = datetime.now(pytz.timezone('Asia/Bangkok')) + timedelta(minutes=15)
        return event_result.get('htmlLink')
    except Exception as e:
        print(f"Error adding to calendar: {e}")
        return None

def remind_marker(minutes_list):
    # เครื่องหมายเลขเตือนที่บอทฝังท้าย description ของ event ที่ตัวเองสร้าง: [remind:1440,180]
    # เหตุผล: reminder overrides ที่ service account ตั้งตอน insert/patch ไม่ติดจริงบนปฏิทินครอบครัว
    # (เจอ 2 ครั้ง 22 ต.ค. — นัดสรุปจากบทสนทนา + เที่ยวบิน) ตัวเตือนจึงอ่านเลขจากเครื่องหมายนี้แทนเมื่อ event เป็น useDefault
    return "[remind:" + ",".join(str(int(m)) for m in minutes_list) + "]"

def parse_remind_marker(description):
    if not description:
        return None
    m = re.search(r'\[remind:([0-9,]+)\]', description)
    if not m:
        return None
    try:
        vals = [int(x) for x in m.group(1).split(',') if x.strip()]
        return vals[:5] or None
    except Exception:
        return None

def parse_add_reminder_minutes(text):
    # คำสั่งต่อเนื่อง "เพิ่มแจ้งเตือนล่วงหน้า 1 วัน" — คืนจำนวนนาที หรือ None ถ้าไม่ใช่คำสั่งนี้ (เพิ่ม 30 ต.ค. 2569)
    # เคสจริง 30 ต.ค.: นายพิมพ์สั่งหลังบอทเพิ่งลงนัดอากง แต่บอทเงียบ เพราะข้อความนี้ไม่ใช่ทั้งคำถามตาราง
    # และไม่ใช่นัดใหม่ (ไม่มีวัน/เวลาเริ่มของตัวเอง) — ต้องมีตัวดักเฉพาะก่อนถึงโหมดสร้างนัด
    t = text.strip()
    if any(v in t for v in QA_CREATE_VERBS):
        return None
    # รับทั้ง "แจ้งเตือน" และ "แจ้งล่วงหน้า" (เคสเทสต์สด 21:03: นายพิมพ์ "เพิ่มแจ้งล่วงหน้า 1 วันให้ด้วย" ไม่มีคำว่า เตือน บอทเลยเงียบ)
    if ('เตือน' not in t and 'แจ้งล่วงหน้า' not in t) or ('เพิ่ม' not in t and 'ล่วงหน้า' not in t):
        return None
    m = re.search(r'(\d+)\s*วัน', t)
    if m:
        return int(m.group(1)) * 1440
    m = re.search(r'(\d+)\s*ชั่วโมง', t)
    if m:
        return int(m.group(1)) * 60
    m = re.search(r'(\d+)\s*นาที', t)
    if m:
        return int(m.group(1))
    return None

THAI_NUM_WORDS = {
    'สิบเอ็ด': 11, 'สิบสอง': 12, 'สิบ': 10, 'หนึ่ง': 1, 'สอง': 2, 'สาม': 3, 'สี่': 4,
    'ห้า': 5, 'หก': 6, 'เจ็ด': 7, 'แปด': 8, 'เก้า': 9,
}

def _normalize_thai_clock_words(seg):
    # แปลงเลขคำไทยในวลีบอกเวลาให้เป็นตัวเลขก่อน regex จับ (เพิ่ม 31 ต.ค. 2569 รอบ 5)
    # เคสจริงเทสต์สด r4: นายพิมพ์ "เพิ่มแจ้งเตือนวันนี้ตอนสองทุ่มให้ด้วย" — parser เดิมรับเฉพาะตัวเลข
    # จึงอ่าน "สองทุ่ม" ไม่ออก คำสั่งหลุดไปโหมดสร้างนัดจนเกิดนัดปลอมชื่อ "แจ้งเตือน" และทับ LAST_EVENT
    words = sorted(THAI_NUM_WORDS, key=len, reverse=True)
    alt = '|'.join(words)
    seg = re.sub(rf'(ตี\s*)({alt})', lambda m: f"ตี{THAI_NUM_WORDS[m.group(2)]}", seg)
    seg = re.sub(rf'(บ่าย\s*)({alt})', lambda m: f"บ่าย{THAI_NUM_WORDS[m.group(2)]}", seg)
    seg = re.sub(rf'({alt})(\s*ทุ่ม)', lambda m: f"{THAI_NUM_WORDS[m.group(1)]}ทุ่ม", seg)
    seg = re.sub(rf'({alt})(\s*โมง)', lambda m: f"{THAI_NUM_WORDS[m.group(1)]}โมง", seg)
    return seg

def parse_absolute_reminder_clock(text):
    # เวลาเตือนแบบตายตัว เช่น "แจ้งตอน 8 โมงเช้า" → คืน (ชั่วโมง, นาที) หรือ None (เพิ่ม 30 ต.ค. 2569 รอบ 2)
    # เคสจริงจากเทสต์สด 20:47: นายขอ "แจ้งเตือนล่วงหน้าขอให้แจ้งตอน 8 โมงเช้าน่ะ" บอทเงียบ เพราะตัวดักเดิม
    # รู้จักเฉพาะเตือนแบบระยะล่วงหน้า (X วัน/ชั่วโมง/นาที) ไม่รู้จักเวลาตายตัว
    # รั้วกันชน: ต้องมีคำว่า "เตือน" และ "ตอน" นำหน้าเวลา และต้องไม่ใช่ประโยคสร้างนัด (เวลาเริ่มงานของนัดใหม่
    # ก็มักตามหลังคำว่า "ตอน" เหมือนกัน เช่น "บันทึกนัด...ตอน 21:00" — ห้ามแย่ง)
    t = text.strip()
    if ('เตือน' not in t and 'แจ้ง' not in t) or 'ตอน' not in t:
        return None
    if any(v in t for v in QA_CREATE_VERBS):
        return None
    seg = _normalize_thai_clock_words(t.split('ตอน', 1)[1])
    half = 30 if 'ครึ่ง' in seg else 0
    m = re.search(r'(\d{1,2})[:.](\d{2})', seg)
    if m:
        return int(m.group(1)) % 24, int(m.group(2)) % 60
    m = re.search(r'บ่าย\s*(\d{1,2})\s*โมง', seg)
    if m:
        return 12 + (int(m.group(1)) % 12), half
    m = re.search(r'บ่าย\s*(\d{1,2})(?!\d)', seg)
    if m:
        return 12 + (int(m.group(1)) % 12), half
    m = re.search(r'ตี\s*(\d{1,2})', seg)
    if m:
        return int(m.group(1)) % 12, half
    m = re.search(r'(\d{1,2})\s*ทุ่ม', seg)
    if m:
        return (18 + int(m.group(1))) % 24, half
    m = re.search(r'(\d{1,2})\s*โมง', seg)
    if m:
        return int(m.group(1)) % 12, half
    if 'เที่ยงคืน' in seg:
        return 0, 0
    if 'เที่ยง' in seg:
        return 12, 0
    return None

def absolute_reminder_minutes(start_time_str, hh, mm, now):
    # แปลงเวลาเตือนตายตัวเป็น "นาทีก่อนเริ่มงาน": ใช้เวลานั้นในวันงานก่อน ถ้าเลยเวลาเริ่มงานไปแล้ว
    # (เช่น งานเริ่ม 07:00 แต่ขอเตือน 08:00) ให้ถอยไปวันก่อนหน้าแทน คืน None ถ้าเวลาที่ได้ผ่านไปแล้ว
    try:
        tz = pytz.timezone('Asia/Bangkok')
        start_dt = tz.localize(datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M:%S'))
        cand = start_dt.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if cand >= start_dt:
            cand -= timedelta(days=1)
        if cand <= now:
            return None
        return int((start_dt - cand).total_seconds() // 60)
    except Exception:
        return None

def looks_like_add_reminder(text):
    # ข้อความนี้ "หน้าตาเหมือนคำสั่งเพิ่มเตือน" ไหม — ใช้เป็นรั้วชั้นสุดท้าย (เพิ่ม 31 ต.ค. 2569 รอบ 5)
    # เคสจริง r4: "เพิ่มแจ้งเตือนวันนี้ตอนสองทุ่ม" parser อ่านไม่ออกแล้วคืน None ข้อความจึงหลุดไปโหมดสร้างนัด
    # Gemini เลยสร้างนัดปลอมชื่อ "แจ้งเตือน" เริ่มวันนี้ 20:00 และทับ LAST_EVENT ทำข้อมูลติดต่อตามไปผิดนัด
    # กฎใหม่: เหมือนคำสั่งเพิ่มเตือนแต่อ่านเวลาไม่ออก = ตอบขอให้พิมพ์ใหม่ ห้ามหลุดไปสร้างนัดเด็ดขาด
    t = (text or '').strip()
    if any(v in t for v in QA_CREATE_VERBS):
        return False
    if 'เพิ่ม' in t and ('เตือน' in t or 'แจ้ง' in t):
        return True
    return 'แจ้งล่วงหน้า' in t or 'เตือนล่วงหน้า' in t

def handle_add_reminder_request(event, msg_text):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่ใช่คำสั่งเพิ่มเวลาเตือน
    minutes = parse_add_reminder_minutes(msg_text)
    clock = parse_absolute_reminder_clock(msg_text)
    if minutes is None and clock is None:
        if looks_like_add_reminder(msg_text):
            return ("ขอโทษครับ อ่านเวลาเตือนที่ขอไม่ออกครับ 🙏 ลองพิมพ์แบบนี้ได้เลยครับ "
                    "เช่น \"เพิ่มแจ้งเตือนล่วงหน้า 1 วัน\" หรือ \"เพิ่มแจ้งเตือนตอน 20:00\" "
                    "(บอทไม่สร้างนัดใหม่จากประโยคนี้ให้นะครับ)")
        return None
    scope = qa_scope(event)
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    if (not LAST_EVENT.get('event_id') or LAST_EVENT.get('scope') != scope
            or not LAST_EVENT.get('expires') or now > LAST_EVENT['expires']):
        return "ขอโทษครับ ไม่แน่ใจว่าหมายถึงนัดไหนครับ รบกวนสร้างนัดใหม่พร้อมบอกเวลาเตือนในประโยคเดียวได้เลยครับ เช่น \"เตือนล่วงหน้า 1 วัน\""
    try:
        abs_note = None
        if clock is not None:
            # ระบุเวลาตายตัวมาชัด ๆ ให้ความสำคัญกว่าแบบระยะล่วงหน้า (เช่น "เตือนล่วงหน้า ขอแจ้งตอน 8 โมงเช้า")
            abs_minutes = absolute_reminder_minutes(LAST_EVENT.get('start_time'), clock[0], clock[1], now)
            if abs_minutes is None:
                return "ขอโทษครับ เวลาเตือนที่ขอคำนวณแล้วผ่านไปแล้วหรือไม่ทันเวลาเริ่มงานครับ ลองบอกเป็นเตือนล่วงหน้าแบบชั่วโมง/วันแทนนะครับ"
            minutes = abs_minutes
            abs_note = f"{clock[0]:02d}:{clock[1]:02d}"
        service = get_calendar_service()
        ev = service.events().get(calendarId=FAMILY_CALENDAR_ID, eventId=LAST_EVENT['event_id']).execute()
        desc = ev.get('description', '') or ''
        old = parse_remind_marker(desc) or LAST_EVENT.get('reminders') or [30]
        new_list = sorted(set(old + [minutes]), reverse=True)[:5]
        marker = remind_marker(new_list)
        if '[remind:' in desc:
            new_desc = re.sub(r'\[remind:[0-9,]+\]', marker, desc)
        else:
            new_desc = (desc + '\n' + marker).strip()
        overrides = [{'method': 'popup', 'minutes': int(m)} for m in new_list]
        # ตามกฎเหล็กของบ้านนี้: ตัวเลขเตือนจริงให้ยึด [remind:...] ใน description เป็นหลัก
        # (overrides ตอน patch ของ service account เคยไม่ติด) จึง patch ทั้งสองอย่างพร้อมกัน
        service.events().patch(
            calendarId=FAMILY_CALENDAR_ID,
            eventId=LAST_EVENT['event_id'],
            body={'description': new_desc, 'reminders': {'useDefault': False, 'overrides': overrides}},
        ).execute()
        LAST_EVENT['reminders'] = new_list

        def fmt_lead(m):
            if m >= 1440 and m % 1440 == 0:
                return f"{m // 1440} วัน"
            if m >= 60 and m % 60 == 0:
                return f"{m // 60} ชั่วโมง"
            return f"{m} นาที"

        lead_text = ", ".join(fmt_lead(m) for m in new_list)
        reply = f"🔔 เพิ่มแจ้งเตือนให้แล้วครับ\n📌 หัวข้อ: {LAST_EVENT.get('summary', 'นัดหมาย')}\n🔔 แจ้งเตือนล่วงหน้า: {lead_text}"
        if abs_note:
            reply += f"\n⏰ เวลาเตือนที่เพิ่ม: {abs_note} น."
        return reply
    except Exception as e:
        print(f"Add reminder error: {e}")
        return "❌ เพิ่มแจ้งเตือนไม่สำเร็จครับ ลองใหม่อีกครั้งนะครับ"

# ===== แนบข้อมูลติดต่อลงนัดล่าสุด (เพิ่ม 31 ต.ค. 2569 ข้อ 2) =====
# เคสจริง 30 ต.ค.: บอทลงนัด "ช่างตัดหญ้า/ตัดต้นไม้ 3 พ.ย. 09:30" จากข้อความของอาหนุ่ย
# แล้วอาหนุ่ยส่งข้อมูลติดต่อช่าง (เบอร์โทร + ลิงก์ Facebook) ตามมาในกลุ่ม แต่บอทไม่ได้เก็บเข้า description
# ของนัดนั้นเลย — คนเปิดปฏิทินทีหลังจะไม่เห็นช่องทางติดต่อช่าง ต้องกลับไปไล่หาในแชตเอง
# วิธีแก้แบบจำกัดขอบเขต (deterministic ล้วน ไม่ใช้ AI): เฉพาะข้อความที่มี "เบอร์โทร หรือ ลิงก์" ชัดเจน
# และมาภายในหน้าต่างเดียวกับคำสั่งต่อเนื่องอื่น ๆ (LAST_EVENT 15 นาที, scope กลุ่ม/ผู้ส่งเดียวกัน)
# ถึงจะผูกเป็นข้อมูลติดต่อของนัดล่าสุด — ข้อความเบอร์/ลิงก์ที่มาในเวลาปกติ (ไม่มีนัดสด) บอทจะไม่แตะ เงียบตามเดิม
PHONE_RE = re.compile(r'0\d{1,2}[-\s]?\d{3,4}[-\s]?\d{4}')
URL_RE = re.compile(r'(https?://\S+|www\.\S+|facebook\.com/\S+|fb\.me/\S+|line\.me/\S+)')

def extract_contact_info(text):
    # คืนข้อความต้นฉบับ (ตัดสั้น 300 ตัวอักษร) ถ้าเป็นข้อมูลติดต่อที่แนบได้ ไม่ใช่คืน None
    t = (text or '').strip()
    if not (PHONE_RE.search(t) or URL_RE.search(t)):
        return None
    # กันชนนัดใหม่: ข้อความที่มี "เวลา + ตัวชี้วัน/คำว่านัดหรือเตือน" คือประกาศนัดของตัวเอง (แบบที่ Gemini จับลงปฏิทิน)
    # ให้โหมดสร้างนัดจัดการ ไม่แย่งมาแนบกับนัดก่อนหน้า — ข้อมูลติดต่อตามนัดปกติจะมีแค่เบอร์/ลิงก์ ไม่มีเวลางานของตัวเอง
    if re.search(r'\d{1,2}[:.]\d{2}|\d{1,2}\s*โมง', t):
        day_or_cmd_cues = ['วันนี้', 'พรุ่งนี้', 'มะรืน', 'วันที่', 'นัด', 'เตือน',
                           'วันจันทร์', 'วันอังคาร', 'วันพุธ', 'วันพฤหัส', 'วันศุกร์', 'วันเสาร์', 'วันอาทิตย์']
        if any(c in t for c in day_or_cmd_cues) or any(v in t for v in QA_CREATE_VERBS):
            return None
    return t[:300]

def insert_before_remind_marker(desc, line):
    # description ของ event ที่บอทสร้างมี [remind:...] ปิดท้าย และตัวเตือนอ่านเลขเตือนจาก marker นี้
    # ข้อมูลใหม่จึงต้องแทรก "ก่อน" marker เสมอ — ต่อท้าย marker จะทำให้ marker ไม่ปิดท้ายตามกฎเหล็กเดิม
    desc = desc or ''
    if '[remind:' in desc:
        return re.sub(r'\[remind:[0-9,]+\]', lambda m: line + '\n' + m.group(0), desc, count=1)
    return (desc + '\n' + line).strip() if desc else line

def handle_contact_attach(event, msg_text):
    # คืนข้อความตอบกลับ หรือ None ถ้าข้อความนี้ไม่ใช่ข้อมูลติดต่อของนัดล่าสุด (บอทเงียบตามเดิม)
    contact = extract_contact_info(msg_text)
    if not contact:
        return None
    scope = qa_scope(event)
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    if (not LAST_EVENT.get('event_id') or LAST_EVENT.get('scope') != scope
            or not LAST_EVENT.get('expires') or now > LAST_EVENT['expires']):
        return None
    try:
        service = get_calendar_service()
        ev = service.events().get(calendarId=FAMILY_CALENDAR_ID, eventId=LAST_EVENT['event_id']).execute()
        desc = ev.get('description', '') or ''
        if contact in desc:
            return f"📞 ข้อมูลติดต่อนี้บันทึกอยู่ในนัด \"{LAST_EVENT.get('summary', 'นัดหมาย')}\" แล้วครับ"
        line = f"📞 ข้อมูลติดต่อ: {contact}"
        new_desc = insert_before_remind_marker(desc, line)
        service.events().patch(
            calendarId=FAMILY_CALENDAR_ID,
            eventId=LAST_EVENT['event_id'],
            body={'description': new_desc},
        ).execute()
        return (f"📞 บันทึกข้อมูลติดต่อลงนัดให้แล้วครับ\n"
                f"📌 หัวข้อ: {LAST_EVENT.get('summary', 'นัดหมาย')}\n"
                f"📞 {contact}")
    except Exception as e:
        print(f"Contact attach error: {e}")
        return "❌ บันทึกข้อมูลติดต่อไม่สำเร็จครับ ลองส่งใหม่อีกครั้งนะครับ"

def reminder_due(fire_time, now, grace_minutes=5):
    # ถึงเวลาเตือนหรือยัง: ยิงได้ตั้งแต่ fire_time ถึง fire_time + grace (เผื่อรอบเช็กคลาด/process เพิ่งตื่น)
    return fire_time <= now <= fire_time + timedelta(minutes=grace_minutes)

# ===== รอบ 19: เตือนเฉพาะเรื่อง ยิงตรงหาคนที่รับผิดชอบ (ชิมลางกับ "เปิดไฟ" → อากง) =====
# เคสจริง/ตัวเลขจริง 6 พ.ย. 2569: นายเปิด OA Manager เช็กยอด push เดือน พ.ย. ใช้ไป 70 จาก 300
# ใน 5 วันแรก ทั้งที่ตัวเตือนยิงจริงแค่ ~7 ครั้ง (เปิดไฟ 5 เย็น + วันพระสไตล์เก่า 2 ครั้ง) —
# เพราะ LINE นับ push เข้ากลุ่ม "ตามจำนวนคนที่ได้รับ" กลุ่มบ้านตั้งทองมีสมาชิก 11 รวมตัวบอท
# คนรับจริง 10 คน ยิง 1 ครั้งจึงเสีย 10 โควตา และเปิดไฟอย่างเดียว 30 วัน = 300 = โควตาฟรี
# ทั้งเดือนพอดี ยังไม่รวมนัดอื่น นายจึงเคาะให้ลอง: งานประจำที่เป็นของคนเดียว ให้ยิงตรงหาคนนั้น
# (นับ 1 ต่อครั้ง) เริ่มชิมลางเฉพาะ "เปิดไฟหน้าบ้าน" ซึ่งเป็นงานของอากง — คนเปิดไฟตัวจริงที่
# ตอบรับเตือนในกลุ่มเองทุกเย็น ("เปิดไฟละครับ") ถ้าผลดีค่อยเพิ่มเรื่องอื่นเข้าเส้นทางนี้ทีหลัง
# userId ของผู้รับตั้งผ่าน env บน Render อย่างเดียว ไม่ฝังค่าในโค้ด (หลักเดียวกับ credentials
# ชุดอื่นของระบบนี้ และกันส่งผิดคนถ้าวันหลังเปลี่ยนผู้รับผิดชอบ) — ถ้ายังไม่ตั้ง env ตัวที่ตรงไว้
# พฤติกรรมจะเท่าเดิมทุกอย่างคือยิงเข้ากลุ่ม เพราะ direct_reminder_target คืน None
DIRECT_REMINDER_ROUTES = [
    ('เปิดไฟ', 'LIGHT_REMINDER_USER_ID'),
]

def direct_reminder_target(summary):
    """คืน userId ปลายทางยิงตรงของอีเวนต์นี้ หรือ None ถ้าเรื่องนี้ให้ยิงเข้ากลุ่มตามปกติ"""
    for keyword, env_name in DIRECT_REMINDER_ROUTES:
        if keyword in (summary or ''):
            uid = os.environ.get(env_name)
            if uid:
                return uid
    return None

# ===== รอบ 23 ข้อ 6: โหมด "นัดส่วนตัว" — เตือนยิงตรงหานายคนเดียว ไม่เข้ากลุ่ม =====
# เคสต้นเหตุ: นัดประชุมกรรมการหมู่บ้าน อ. 10 พ.ย. 2569 13:00 เป็นนัดของนายคนเดียว
# นายอยากได้เตือนส่วนตัวผ่าน LINE แต่ Bot A เตือนรายอีเวนต์แบบ DM ไม่ได้ (ตัวเตือนยิงเข้ากลุ่ม
# เป็นหลัก) คืนนั้นเลยต้องใช้วิธีอ้อม: ลงนัดซ้ำในปฏิทินครอบครัวชื่อ "...(ของนาย)" พร้อมแท็ก
# [remind:60] ให้ตัวเตือนยิงเข้ากลุ่มเป็นสำรองแทน — ทั้งบ้านเห็นนัดส่วนตัวของนายโดยไม่จำเป็น
# รอบนี้ใช้กลไกยิงตรงของรอบ 19 (direct) กับปลายทาง ADMIN_USER_ID: อีเวนต์ที่มีสัญญาณว่า
# เป็นของนายคนเดียว — summary มี "(ของนาย)" หรือ description มีแท็ก [personal] —
# ให้ reminder push ตรงหานาย (นับโควตา 1) ข้ามการยิงกลุ่ม และไม่ถูกกฎข้ามเพราะอยู่ใน
# list ทักทาย (ข้อ 3/รอบ 22) ตัดทิ้ง เพราะเตือนส่วนตัวคือนัดหมายที่เจ้าตัวขอไว้เองโดยตรง
def personal_reminder_target(summary, description):
    """คืน ADMIN_USER_ID ถ้าอีเวนต์นี้เป็นนัดส่วนตัวของนาย (ให้เตือนยิงตรง) ไม่งั้น None"""
    if '(ของนาย)' in (summary or '') or '[personal]' in (description or ''):
        return ADMIN_USER_ID
    return None

def announce_personal_targets(description):
    # รอบ 41: แท็ก [announce-personal:<userId>[,<userId>...]] ใน description
    # คือรายชื่อผู้รับเตือนส่วนตัวของรายการประกาศตาราง — คนโพสต์ และคนทำ
    # รายการนั้น (นายสั่ง 14 ธ.ค. ให้เตือนคนทำส่วนตัวด้วย เช่น อาหนุ่ยซื้อข้าว
    # เตือนอาหนุ่ย) ตัวเตือนยิง push ตรงหาทุกคนในแท็กก่อน 30 นาที แบบเดียว
    # กับเปิดไฟของอากง (รอบ 19) เสียโควตาคนละ 1 ไม่รบกวนกลุ่ม
    # รอบ 45: แท็ก [overnight-personal:<userId>] ของประกาศนอนค้างใช้เส้นทาง
    # ยิงตรงเดียวกัน แต่แยกชื่อแท็กจาก announce-personal เพราะประกาศนอนค้าง
    # ต้องโผล่ในสรุปเช้ากลุ่มด้วย (บ้านต้องรู้ว่าใครไม่อยู่) ต่างจากรายการ
    # ส่วนตัวรอบ 44 ที่ตัดออกจากสรุปกลุ่ม — ดู is_announce_personal_only
    m = re.search(r'\[(?:announce|overnight)-personal:([A-Za-z0-9_,]+)\]', description or '')
    if not m:
        return []
    return [u for u in m.group(1).split(',') if u]

def announce_personal_target(description):
    targets = announce_personal_targets(description)
    return targets[0] if targets else None

def is_announce_personal_only(description):
    # รอบ 44 (เคสจริงเช้า 15 ธ.ค. 2569): นายโพสต์แผนอาหนุ่ยแทนและเลือกเตือน
    # "ส่วนตัว" ไว้ เตือน 30 นาทีก็ยิงตรงหานาย+อาหนุ่ยถูกแล้ว แต่สรุปเช้าในกลุ่ม
    # ยังโชว์รายการส่วนตัวพวกนั้นทั้งชุด เพราะสรุปเช้าอ่านปฏิทินครอบครัวทั้งหมด
    # โดยไม่แยกแท็ก — คนเลือกส่วนตัวแปลว่าไม่ต้องประกาศในกลุ่ม รายการที่มีแท็ก
    # announce-personal และไม่มี announce-group จึงต้องไม่โผล่ในสรุปกลุ่ม
    # (ทั้งหัวข้อวันนี้และพรุ่งนี้ต้องเตรียม) ส่วนโหมดกลุ่มยังโชว์ตามเดิม
    desc = description or ''
    # รอบ 45: อีเวนต์นอนค้างมีแท็ก overnight-personal (push ส่วนตัวเช้าวันไป)
    # แต่ไม่ใช่รายการส่วนตัวล้วน — สรุปเช้ากลุ่มต้องเล่าให้บ้านรู้ว่าใครไม่อยู่
    if '[overnight-trip:' in desc:
        return False
    return '[announce-personal:' in desc and '[announce-group]' not in desc

def reminder_window_minutes(minutes, grace, description):
    # รอบ 44 (เคสเดียวกัน): รายการ 07:00 ตื่นไปทำงานของอาหนุ่ยพลาดเตือน 06:30
    # เพราะ Render free หลับ 06:22 ตื่น 07:11 รายการเริ่มไปแล้ว — เตือนส่วนตัว
    # จากประกาศตารางคือสิ่งที่เจ้าของแผนรอใช้จริง (วัดผลที่อาหนุ่ยใช้ต่อ) ถ้าเครื่อง
    # ตื่นช้าแต่รายการยังไม่เริ่ม ให้ตามเตือนทันทีจนถึงเวลาเริ่ม แทนหน้าต่าง 15 นาที
    # เดิมที่หลุดแล้วหายเงียบ เตือนชนิดอื่นคงหน้าต่างเดิมทุกอย่าง
    if minutes >= 1440:
        window = max(grace, 12 * 60)
    elif minutes >= 180:
        window = max(grace, 60)
    else:
        window = max(grace, 15)
    if announce_personal_targets(description) and minutes <= 60:
        window = max(window, minutes)
    return window

def any_direct_target(summary, description):
    # ปลายทางยิงตรงรวมทุกเส้นทาง (ส่วนตัวของนายมาก่อน แล้วค่อยประกาศตารางรอบ 41
    # แล้วค่อยเส้นทางเฉพาะเรื่องรอบ 19)
    return (personal_reminder_target(summary, description)
            or announce_personal_target(description)
            or direct_reminder_target(summary))

# ===== รอบ 26 ข้อ 1: สถานะ "ยิงเตือนนี้ไปแล้ว" เก็บลง bot_state ให้รอดข้ามรีสตาร์ต/deploy =====
# เคสจริง 11 พ.ย. 2569: deploy r25 ตอน 11:08 น. ทับหน้าต่างตามเก็บ (catch-up 12 ชม.) ของ
# "เตือนล่วงหน้า 1 วัน" นัด รพ. ของอากงพอดี — process ใหม่เริ่มด้วย set ว่างเปล่า เตือนตัวเดิม
# ที่ยิงไปก่อน deploy แล้วจึงยิงซ้ำเข้ากลุ่มอีกครั้ง ทั้งบ้านเห็นเตือนเดิมสองรอบในเช้าเดียวกัน
# ต้นเหตุเดียวกับธงทักทายเช้ารอบ 20 เป๊ะ ๆ: สถานะที่ต้องจำข้ามการรีสตาร์ตดันเก็บในหน่วยความจำ
# วิธีเก็บ: key เดียวในชีต bot_state ชื่อ "notified_reminders" ค่าเป็น JSON {key เตือน: วันที่ยิง
# (YYYY-MM-DD)} — ตอน worker เริ่มให้โหลดเข้า set, ทุกครั้งที่ mark ว่ายิงแล้วให้เขียนกลับทั้งก้อน
# พร้อมตัด key ที่วันที่เก่ากว่า 2 วันทิ้ง (หน้าต่างตามเก็บยาวสุดคือ 12 ชม. + รอบแรกหลังรีสตาร์ต
# 15 นาที เก็บ 2 วันจึงครอบทุกกรณีที่ key ยังมีโอกาสถูกเช็กซ้ำ และกันชีตบวมสะสมตลอดอายุระบบ)
# ชีตอ่าน/เขียนไม่ได้ = ใช้หน่วยความจำอย่างเดียวต่อไปเงียบ ๆ (พฤติกรรมเท่า r25) ห้ามล้มตัวเตือน

NOTIFIED_STATE_KEY = "notified_reminders"
NOTIFIED_KEEP_DAYS = 2

def _notified_date_fresh(date_str, today):
    # วันที่ยิง (YYYY-MM-DD) ยังอยู่ในช่วงเก็บ (ไม่เก่ากว่า NOTIFIED_KEEP_DAYS วัน) ไหม
    try:
        d = datetime.strptime(str(date_str), '%Y-%m-%d').date()
    except Exception:
        return False
    return (today - d).days <= NOTIFIED_KEEP_DAYS

def load_persisted_notified():
    # โหลด {key เตือน: วันที่ยิง} จาก bot_state — อ่านไม่ได้/รูปแบบพัง = {} (ผู้เรียกใช้หน่วยความจำเปล่าต่อ)
    ok, raw = read_state_value(NOTIFIED_STATE_KEY)
    if not ok or not raw:
        return {}
    try:
        data = json.loads(raw)
    except Exception:
        return {}
    if not isinstance(data, dict):
        return {}
    today = datetime.now(pytz.timezone('Asia/Bangkok')).date()
    return {k: v for k, v in data.items() if _notified_date_fresh(v, today)}

def save_persisted_notified(mapping):
    # เขียน {key เตือน: วันที่ยิง} กลับลง bot_state หลังตัดตัวเก่าเกินช่วงเก็บ — คืนผลจากตัวเขียน state
    # (เขียนไม่สำเร็จผู้เรียกไม่ต้องทำอะไรต่อ รอบถัดไปค่อยว่ากันใหม่ สถานะในหน่วยความจำยังถูกอยู่)
    today = datetime.now(pytz.timezone('Asia/Bangkok')).date()
    pruned = {k: v for k, v in mapping.items() if _notified_date_fresh(v, today)}
    return write_state_value(NOTIFIED_STATE_KEY, json.dumps(pruned, ensure_ascii=False))

def background_calendar_reminder_worker():
    notified = set()
    # รอบ 26 ข้อ 1: โหลด key ที่เคยยิงจาก bot_state เข้า set ตั้งแต่เริ่ม — deploy/รีสตาร์ต
    # กลางหน้าต่างตามเก็บจะไม่ยิงซ้ำอีก (เคส 11 พ.ย. 2569 ในคอมเมนต์หัวส่วนด้านบน)
    fired_map = load_persisted_notified()
    notified.update(fired_map.keys())

    def mark_notified(k):
        # จุดเดียวที่แตะสถานะ "ยิงแล้ว": จำในหน่วยความจำ (เช็กเร็วในรอบเดียวกัน) + บันทึกลง
        # bot_state ทันที (รอดข้ามรีสตาร์ต) — ชีตเขียนพลาดให้เงียบไว้ ตัวเตือนเดินต่อด้วยหน่วยความจำ
        notified.add(k)
        fired_map[k] = datetime.now(pytz.timezone('Asia/Bangkok')).strftime('%Y-%m-%d')
        save_persisted_notified(fired_map)
    # รอบแรกหลัง process เริ่ม/รีสตาร์ต: เช็กทันทีไม่ต้องรอ 60 วิ + เผื่อย้อนหลัง 15 นาที
    # (บทเรียน 22 ต.ค.: deploy รอบเย็นทับจังหวะเตือนเปิดไฟ 18:00 พอดี — เธรดเริ่มช้า หน้าต่างเดิม 5 นาทีเลยหลุดเงียบ ๆ)
    first_pass = True
    while True:
        try:
            if not first_pass:
                time.sleep(60)
            grace = 15 if first_pass else 5
            first_pass = False
            service = get_calendar_service()
            tz = pytz.timezone('Asia/Bangkok')
            now = datetime.now(tz)
            # มองไปข้างหน้า 8 วัน เพื่อให้การเตือนล่วงหน้าแบบหลายวัน (เช่น 1 วัน) ยิงได้ทันเวลา
            horizon = now + timedelta(days=8)

            events_result = service.events().list(
                calendarId=FAMILY_CALENDAR_ID,
                timeMin=now.isoformat(),
                timeMax=horizon.isoformat(),
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            events = events_result.get('items', [])

            # รอบ 22: โหลดสถานะทักทายของวันนี้ครั้งเดียวต่อรอบ — วันนี้ทักทาย + list ทั้งวัน
            # ไปแล้วหรือยัง และ list อีเวนต์ไหนไปบ้าง (ใช้ตัดสินข้ามเตือนซ้ำ/อัปเกรด push แรก
            # ในวงเตือนด้านล่าง) ชีตอ่านไม่ได้ = state ว่าง = พฤติกรรมเท่าเดิมทุกอย่าง (เตือนครบ)
            today_str = now.strftime('%Y-%m-%d')
            greeted_today = False
            listed_ids = []
            if FAMILY_GROUP_ID:
                state_map = read_all_state()
                greeted_today = (state_map.get(_greeting_state_key(FAMILY_GROUP_ID)) == today_str
                                 or (MORNING_GREETED.get('date') == today_str
                                     and MORNING_GREETED.get('group') == FAMILY_GROUP_ID))
                if greeted_today:
                    listed_ids = parse_greeting_listed(
                        state_map.get(_greeting_listed_key(FAMILY_GROUP_ID)), today_str)

            for event in events:
                start_str = event['start'].get('dateTime')
                if not start_str:
                    continue  # ข้าม event แบบทั้งวัน (ไม่มีเวลาเริ่ม)
                start_dt = datetime.fromisoformat(start_str).astimezone(tz)

                # อ่านเวลาเตือนจากตัว event เอง — ถ้า event ใช้ค่ามาตรฐานของปฏิทิน ให้ถือว่าเตือนก่อน 30 นาที
                # ยกเว้น event ที่บอทสร้างเอง: อ่านเลขเตือนจากเครื่องหมาย [remind:...] ท้าย description แทน
                reminders = event.get('reminders', {})
                if reminders.get('useDefault', True):
                    offsets = parse_remind_marker(event.get('description', '')) or [30]
                else:
                    offsets = [r.get('minutes', 30) for r in reminders.get('overrides', [])] or [30]

                for minutes in offsets:
                    fire_time = start_dt - timedelta(minutes=minutes)
                    # หน้าต่างยิง: ฐานคือ grace (5 นาทีปกติ, 15 นาทีรอบแรกหลังรีสตาร์ต) แต่เตือนที่ล่วงหน้านาน
                    # ต้องมีหน้าต่างตามเก็บ (catch-up) ยาวกว่านั้น — เคสจริง 2 พ.ย. 2569: เตือนวันพระล่วงหน้า
                    # 1 วัน กำหนดยิง 06:30 ไม่เข้ากลุ่มเลย (ปฏิทินเด้งเตือนนายเองตามปกติ ตัวอีเวนต์ตั้งเตือน
                    # 1440 นาทีถูกต้อง) สาเหตุที่เข้ากันได้กับหลักฐานที่สุดคือ worker/process ไม่ได้ทำงานใน
                    # หน้าต่างแคบ 06:30–06:35 (Render free หลับ/รีสตาร์ต) และโค้ดเดิมไม่มีการตามเก็บ —
                    # เลยเวลาหน้าต่างปุ๊บ เตือนนั้นหายเงียบถาวร ทั้งที่ส่งช้าไปหลายชั่วโมงก็ยังมีประโยชน์
                    # (วันพระ: ยังซื้อดอกไม้ทันภายในวันเดียวกัน) จึงขยาย: เตือน ≥1 วัน → ตามเก็บ 12 ชม.
                    # (ยังเหลือเวลาก่อนอีเวนต์จริงอีก 12 ชม.), เตือน ≥3 ชม. → 60 นาที, อื่น ๆ → อย่างน้อย 15 นาที
                    # ข้อแลกเปลี่ยนที่ยอมรับ: ถ้า process รีสตาร์ตภายในหน้าต่างตามเก็บหลังส่งไปแล้ว อาจส่งซ้ำ
                    # 1 ครั้ง เพราะ notified จำในหน่วยความจำ (แบบเดียวกับทักทายเช้ารอบ 10)
                    # — รอบ 26 ข้อ 1 ยกเลิกข้อยอมรับข้อนี้แล้ว: notified เก็บลง bot_state ตั้งแต่เริ่ม
                    # (ดู load_persisted_notified/mark_notified) รีสตาร์ตแล้วจำได้ว่ายิงอะไรไปแล้ว
                    # เหลือความเสี่ยงซ้ำเฉพาะกรณีชีต bot_state อ่าน/เขียนไม่ได้พอดีในรอบนั้นเท่านั้น
                    window = reminder_window_minutes(
                        minutes, grace, event.get('description', ''))
                    if reminder_due(fire_time, now, window):
                        key = f"{event['id']}|{start_str}|{minutes}"
                        if key in notified:
                            continue

                        if minutes >= 1440 and minutes % 1440 == 0:
                            lead = f"อีก {minutes // 1440} วัน"
                        elif minutes >= 60 and minutes % 60 == 0:
                            lead = f"อีก {minutes // 60} ชั่วโมง"
                        else:
                            lead = f"อีก {minutes} นาที"

                        summary = event.get('summary', 'ไม่มีหัวข้อ')
                        # รอบ 17 (ฟีดแบ็กครอบครัว 3 พ.ย. 2569): อานุกบอกว่าบอทเตือนเยอะ นายจึงเคาะให้
                        # "วันพระ" กับ "น้ำดื่มมาส่ง" ไม่ต้อง push รายตัวอีก — สองเรื่องนี้ไม่มีจังหวะที่
                        # พลาดแล้วเสียหาย (ต่างจากเปิดไฟหน้าบ้าน/ล้อหมุนที่ต้องเป๊ะตามเวลา) และทักทายเช้า
                        # (reply ฟรี ไม่กินโควตา) สรุปให้ครบทั้ง "วันนี้ต้องทำ" และ "พรุ่งนี้ต้องเตรียม"
                        # อยู่แล้ว การ push ซ้ำคือตัวซ้ำที่ทำให้คนในบ้านรำคาญ — เคสจริงเช้า 3 พ.ย. 2569:
                        # push วันพระยิง 06:00 มาตามปกติแต่ยังพ่วงข้อความ "(ซื้อดอกไม้เตรียมไว้)" ใน
                        # วันพระจริง ยิ่งตอกย้ำความสับสนว่าวันไหนต้องซื้อ วันไหนคือวันพระ
                        # tradeoff ที่นายรับทราบตอนเคาะแบบ: ถ้าเช้าวันก่อนวันพระไม่มีใครทักในกลุ่มเลย
                        # บรรทัดเตรียมดอกไม้จะไม่โผล่ — บ้านนี้ทักเช้ากันทุกวัน นายเลยเลือกเก็บโควตาไว้
                        # รอบ 41: รายการจากประกาศตารางที่เจ้าของโพสต์ยืนยันพร้อมเลือก
                        # ช่องเตือนไว้เอง (แท็ก announce-*) ไม่โดนกฎตัด push รอบ 17
                        # แม้ชื่อจะชนคำว่าน้ำดื่มมาส่ง — เขาเลือกให้เตือนโดยตรง
                        if (('วันพระ' in summary or 'น้ำดื่มมาส่ง' in summary)
                                and '[announce-' not in (event.get('description', '') or '')):
                            mark_notified(key)
                            continue
                        alert_text = (
                            f"⏰ **แจ้งเตือนกำหนดการ!**\n"
                            f"📌 เรื่อง: {summary}\n"
                            f"🕒 เริ่ม: {start_dt.strftime('%d/%m %H:%M น.')} ({lead})"
                        )
                        # รอบ 29 ข้อ E(4): แนบท้ายด้วยรายละเอียดที่ต้องรู้ก่อนออกบ้าน
                        # จาก description (เวลาออกบ้านที่จดไว้ + บรรทัดแรกของบล็อก
                        # ขั้นตอน/รายละเอียดเพิ่มเติม) — เดิมข้อมูลพวกนี้จมอยู่ใน
                        # description ของอีเวนต์ ตอน push ดังไม่มีใครเห็น ต้องเปิด
                        # ปฏิทินขุดเอง (เคสใบส่งตัว/ขั้นตอนวันนัด 27 พ.ย. 2569)
                        for _dl in event_detail_lines(event.get('description', '')):
                            alert_text += f"\n{_dl}"

                        # รอบ 22 (ก): รายการนี้อยู่ใน list ทักทายของวันนี้แล้ว และเป็นเตือนธรรมดา
                        # ของงานทั่วไป → ข้าม ไม่ยิงซ้ำให้รกกลุ่ม (เคสจริง 6 พ.ย. 2569: ทักทาย
                        # 09:15 list งานครบ 2 รายการแล้ว เตือนช่างอลูมิเนียม 09:30 ยังตามมาซ้ำ)
                        # รอบ 23 ข้อ 6: นัดส่วนตัวของนายไม่อยู่ในกฎข้ามนี้ — เจ้าตัวขอเตือนส่วนตัว
                        # ไว้เอง เตือนของมันต้องยิงตรงหาเจ้าของเสมอแม้จะอยู่ใน list เช้าแล้วก็ตาม
                        # รอบ 26 ข้อ 2: ขยายให้ครอบ "ชั้น 30 นาทีของนัด รพ. แพตเทิร์นมาตรฐาน
                        # [1440, 30]" ด้วย (ดู reminder_hospital_30_skippable_by_greeting —
                        # เคสเจาะเลือดอากง 12 พ.ย. 2569) เงื่อนไข greeted_today/listed_ids
                        # ชุดเดิมยังคุมอยู่ครบ (ชั้น 1440 ของนัด รพ. มาข้ามได้ในรอบ 29 ข้อ F
                        # ผ่านบล็อกเตือนล่วงหน้า 1 วันด้านล่าง — ไม่ใช่บล็อก 30 นาทีนี้)
                        if (FAMILY_GROUP_ID and greeted_today and start_dt.date() == now.date()
                                and not personal_reminder_target(summary, event.get('description', ''))
                                and not announce_personal_target(event.get('description', ''))
                                and (reminder_skippable_by_greeting(event, minutes, offsets)
                                     or reminder_hospital_30_skippable_by_greeting(event, minutes, offsets))
                                and event['id'] in listed_ids):
                            print(f"Reminder skipped (already in morning list) for {key}")
                            mark_notified(key)
                            continue

                        # รอบ 23 ข้อ 3 (นายเคาะ 9 พ.ย. 2569): ขยายกฎข้ามให้ครอบ "เตือนล่วงหน้า
                        # 1 วัน" ของอีเวนต์ที่ทักทายเช้าวันนี้เล่าไปแล้วในหัวข้อ "พรุ่งนี้ต้องเตรียม"
                        # (เคสไฟล์ท SL507 — ทักทาย 09:31 list ให้แล้ว push เตือนยังยิงซ้ำ 10:30)
                        # เงื่อนไขสำคัญ: ข้ามเฉพาะวันที่ "มีทักทายเกิดขึ้นจริง" เท่านั้น (greeted_today)
                        # วันไหนไม่มีใครทักจนไม่มีทักทาย เตือนล่วงหน้ายังยิงตามปกติเป็นตาข่ายสำรอง
                        # รอบ 29 ข้อ F: นัด รพ. ใช้ฟังก์ชันเฉพาะของมันเพิ่มอีกตัว —
                        # ชั้น 1440 ของนัด รพ. ที่ "ไม่มีการเตรียมตัวล่วงหน้า" ข้ามได้
                        # เมื่อทักทายเล่าไปแล้วใน "พรุ่งนี้ต้องเตรียม" (นายเคาะ 27 พ.ย.
                        # 2569 แทนกฎ "1440 ไม่ข้ามเด็ดขาด" เดิม) ส่วนนัดที่มีเตรียมตัว
                        # (เช่น EEG ต้องอดนอน/สระผมก่อน) ฟังก์ชันคืน False เสมอ push
                        # ยังยิงตามปกติ
                        if (FAMILY_GROUP_ID and greeted_today
                                and start_dt.date() > now.date()
                                and (reminder_1day_skippable_by_greeting(event, minutes, offsets)
                                     or reminder_1day_hospital_skippable_by_greeting(event, minutes, offsets))
                                and event['id'] in listed_ids):
                            print(f"Reminder skipped (1-day advance already in morning prep list) for {key}")
                            mark_notified(key)
                            continue

                        # รอบ 22 (ข): วันนี้ยังไม่มีทักทายเลย และนี่คือเตือนแรกของวัน (เฉพาะ
                        # อีเวนต์ที่เริ่มวันนี้ และไม่ใช่เตือนยิงตรงเฉพาะคน):
                        # - เตือนธรรมดา → อัปเกรด push นี้เป็นทักทาย + list ทั้งวันแทนเตือนเดี่ยว
                        #   (send_greeting_push) ถ้าอีเวนต์ตัวนี้อยู่ใน list ด้วยก็ไม่ต้องส่งซ้ำ
                        # - ประเภทยกเว้น (หาหมอ/เตือนหลายชั้น) → เตือนเดี่ยวต้องชัดที่สุด ให้ list
                        #   ทั้งวันพ่วงท้ายข้อความเตือนนี้แทน แล้วค่อยบันทึกสถานะทักทาย "หลัง"
                        #   push สำเร็จ (claim ทีหลังเฉพาะสาขานี้: ตัวเตือนทำงานเส้นเดียว ความเสี่ยง
                        #   ชนเหลือแค่ทักทายฝั่งข้อความในจังหวะเดียวกัน ผลเสียสุดคือ list ซ้ำ 1 ครั้ง
                        #   ดีกว่า claim ก่อนแล้ว push พังจนวันนั้นถูกจำว่า "ทักแล้ว" ทั้งที่ไม่มีใคร
                        #   เห็นอะไรเลย แล้วเตือนที่เหลือของวันถูกข้ามตามไปด้วย)
                        claim_after_push_ids = None
                        if (FAMILY_GROUP_ID and not greeted_today and start_dt.date() == now.date()
                                and not any_direct_target(summary, event.get('description', ''))):
                            if reminder_skippable_by_greeting(event, minutes, offsets):
                                up_ids = send_greeting_push(now)
                                if up_ids is not None:
                                    greeted_today = True
                                    listed_ids = up_ids
                                    if event['id'] in listed_ids:
                                        mark_notified(key)
                                        continue
                            else:
                                # รอบ 23 ข้อ 8: push แรกของวัน "ในช่วงเช้า" (ก่อน 10:00) ให้เป็น
                                # ทักทายเต็มรูปแบบ (ทักทาย + อากาศสองเมือง + list วันนี้/พรุ่งนี้)
                                # แทนหัวข้อ "แจ้งเตือนกำหนดการ!" + list อย่างเดียว — เคสจริง
                                # 10 พ.ย. 2569: push เตือนไฟล์ท SL507 ตอน 07:30 เป็น push แรกของวัน
                                # แต่ไม่มีทักทาย/พยากรณ์เลยทั้งที่เป็นเช้าวันใหม่ ครอบครัวได้แค่
                                # ข้อความเตือนแห้ง ๆ เงื่อนไขกันพลาด: ใช้ทางนี้เฉพาะเมื่ออีเวนต์
                                # ต้นเหตุอยู่ใน list ของทักทายจริง (ข้อมูลเตือนไม่หาย) ถ้าไม่อยู่
                                # (เช่น อีเวนต์จบไปแล้วก่อนเช้า) ให้ถอยไปพฤติกรรมเดิมด้านล่าง
                                morning_full = False
                                if now.hour < 10:
                                    g_lines, g_ids = compose_greeting_lines(now)
                                    if event['id'] in g_ids:
                                        alert_text = "\n".join(g_lines)
                                        claim_after_push_ids = g_ids
                                        morning_full = True
                                if not morning_full:
                                    entry_lines, entry_ids = today_schedule_entries(now)
                                    if entry_lines:
                                        alert_text += "\n\n📋 วันนี้ทั้งวันครับ\n" + "\n".join(entry_lines)
                                        claim_after_push_ids = entry_ids

                        # ปลายทางปกติ: กลุ่มครอบครัว (หรือแอดมินถ้าไม่ได้ตั้งกลุ่มไว้) — ระบบเหลือ Bot A
                        # ช่องเดียว (ช่องสำรองถูกลบไปแล้ว ดูคอมเมนต์เก็บกวาดรอบ 9 ต้นไฟล์) ถ้าเจอ 429 =
                        # โควตา push ของเดือนนั้นหมด ให้บันทึก log ไว้ชัด ๆ ไม่มีการสลับช่องอีก
                        # รอบ 19: ถ้าเรื่องนี้มีเส้นทางยิงตรง (ดู DIRECT_REMINDER_ROUTES ด้านบน เช่น
                        # เปิดไฟ → อากง) ให้ลองยิงตรงก่อน — สำเร็จ = เสียโควตาแค่ 1 แทน 10 และให้ log
                        # ไว้ชัด ๆ (ปกติ push สำเร็จไม่มี log เลย) นายจะได้ตรวจจาก Render log ได้ว่า
                        # เย็นนี้เตือนไปทางช่องตรงจริง ถ้ายิงตรงไม่ผ่านด้วยเหตุใดก็ตาม (ผู้รับยังไม่ได้
                        # แอดบอทเป็นเพื่อน/บล็อก/เครือข่ายสะดุด) ให้ถอยไปยิงกลุ่มตามเดิมในรอบเดียวกัน
                        # เตือนต้องไม่หายเพราะการทดลองประหยัดโควตา
                        group_target = FAMILY_GROUP_ID or ADMIN_USER_ID
                        # รอบ 23 ข้อ 6: เส้นทางยิงตรงรวม "นัดส่วนตัวของนาย" ด้วย (ดู
                        # personal_reminder_target) — log แยกป้าย (personal) ไว้ให้นายตรวจย้อนหลังได้
                        direct_target = any_direct_target(summary, event.get('description', ''))
                        is_personal = bool(personal_reminder_target(summary, event.get('description', '')))
                        # รอบ 41: รายการประกาศตารางอาจมีผู้รับเตือนส่วนตัวหลายคน
                        # (คนโพสต์ + คนทำ) และถ้าเจ้าของเลือกโหมดกลุ่ม แท็ก
                        # [announce-group] สั่งให้ยิงกลุ่มด้วย ไม่ใช่แทนกัน
                        announce_targets = announce_personal_targets(event.get('description', ''))
                        direct_targets = announce_targets or ([direct_target] if direct_target else [])
                        want_group = '[announce-group]' in (event.get('description', '') or '')
                        sent_direct = False
                        group_push_ok = False
                        for _dt in direct_targets:
                            try:
                                line_bot_api.push_message(_dt, TextSendMessage(text=alert_text))
                                sent_direct = True
                                print(f"Reminder push sent DIRECT{' (personal)' if is_personal else ''} (counts as 1) for {key}")
                            except Exception as e:
                                print(f"Reminder direct push failed for {key}: {e} - falling back to group")
                        if (want_group or not sent_direct) and group_target:
                            try:
                                line_bot_api.push_message(group_target, TextSendMessage(text=alert_text))
                                group_push_ok = True
                            except LineBotApiError as e:
                                if getattr(e, 'status_code', None) == 429:
                                    print(f"Reminder push blocked by monthly quota (429) for {key}")
                                else:
                                    # push ไม่ผ่านก็ถือว่าพยายามกับ occurrence นี้แล้ว ไม่ retry ซ้ำทุก 60 วิจน log รก
                                    print(f"Reminder push failed for {key}: {e}")
                            except Exception as e:
                                print(f"Reminder push failed for {key}: {e}")

                        # รอบ 22 (ข ต่อ): สาขายกเว้นที่พ่วง list ทั้งวันไปกับเตือนเดี่ยว —
                        # push เข้ากลุ่มสำเร็จแล้วจึงบันทึกสถานะทักทายของวันนี้ (ดูเหตุผลด้านบน)
                        if claim_after_push_ids is not None and group_push_ok:
                            if claim_greeting_state(FAMILY_GROUP_ID, today_str, claim_after_push_ids):
                                greeted_today = True
                                listed_ids = claim_after_push_ids

                        mark_notified(key)
        except Exception as e:
            print(f"Reminder worker error: {e}")

# เริ่มเธรดเตือนนัดหมายตั้งแต่ตอน import โมดูล — ต้องอยู่นอก if __name__
# ไม่งั้นตอนรันใต้ gunicorn บน Render เธรดนี้จะไม่เริ่มทำงานเลย
reminder_thread = threading.Thread(target=background_calendar_reminder_worker, daemon=True)
reminder_thread.start()

# ===== ข้อ 5 (รอบ 10): ทักทายเช้าคนแรกของวัน + พยากรณ์อากาศ/ฝุ่นสองบ้าน =====
# ที่มา: ทุกเช้าคนในบ้านตั้งทองทัก "สวัสดี" กันในกลุ่มเป็นข้อความแรก ๆ ของวันอยู่แล้ว (เช่น อากงทัก 08:05
# อาหนุ่ยตอบ 08:54 เมื่อ 31 ต.ค. 2569) นายอยากให้บอทใช้จังหวะนั้น — เงื่อนไขของนายคือ "รอข้อความแรกของวัน
# จากคนจริงก่อน" ไม่ยิง push เองตามเวลา เพราะบ้านนี้ไม่มีเวลาเริ่มวันตายตัวและ push กินโควตารายเดือน
# บอทจึงใช้ reply (ฟรี) แนบท้ายข้อความเช้าแรกที่ตัวเองไม่ได้ตอบอะไรอยู่แล้ว วันละครั้งเดียวต่อกลุ่ม
# ข้อมูลอากาศ: Open-Meteo (ฟรี ไม่ต้องใช้ API key) — ⚠️ บทเรียนตอนออกแบบ (เช็กข้อมูลจริง 31 ต.ค.):
# ค่า us_aqi ดิบจาก API ไม่สอดคล้องกับ PM2.5 ของมันเอง (ฝุ่นสูงสุด 28 µg/m³ แต่ AQI โผล่ 175)
# จึงรายงาน PM2.5 เป็น µg/m³ ตรง ๆ และจัดระดับด้วยเกณฑ์ไทย ไม่ใช้ค่าดัชนีสำเร็จรูปที่ไม่น่าเชื่อ
MORNING_GREETED = {'date': None, 'group': None}
# รอบ 46: ทักทายเช้าที่ reply ไม่สำเร็จเพราะ reply token หมดอายุ (เคสจริงเช้า
# 16 ธ.ค. 2569: เครื่อง Render หลับอยู่ อาหนุ่ยทัก 09:30 เครื่องใช้เวลาตื่น +
# ประกอบข้อความจน token ของข้อความ "555" หมดอายุ log ขึ้น Invalid reply token
# แล้วทักทายออกทาง push กินโควตาแทน) — เก็บธง "รอข้อความถัดไป" ไว้ ตัวเตือน
# จะไม่ push ทักทายแทนในช่วงเช้า (ก่อน 11:00) ข้อความถัดไปในกลุ่มจะ reply ฟรี
# ให้เอง เลยหน้าต่างเช้าไปแล้วค่อยกลับไปกฎ push เดิม (เตือนแรกของวันอัปเกรด
# เป็นทักทาย) ธงนี้อยู่หน่วยความจำอย่างเดียวพอ เพราะเครื่องตื่นแล้วในเช้านั้น
GREETING_PENDING = {'date': None, 'group': None}
# รอบ 18: ล็อกสำหรับจองสิทธิ์ทักทายเช้า — เคสจริง 5 พ.ย. 2569 ข้อความเช้า 2 อันมาติดกัน
# ห่างกัน 2 วินาทีถูกประมวลผลพร้อมกันสองเส้น ทั้งคู่เช็กธงก่อนอีกฝ่ายตั้งธงทัน (ธงเดิมตั้งหลัง
# ดึงอากาศเสร็จ ซึ่งกินเวลาหลายวินาที) เลยทักซ้ำ 2 รอบ ดู maybe_morning_greeting ด้านล่าง
MORNING_GREETING_LOCK = threading.Lock()
WEATHER_CITIES = [
    ('เชียงใหม่', 18.7883, 98.9853),
    ('อยุธยา', 14.3532, 100.5689),
]

def pm25_level_text(value):
    # ระดับฝุ่นตามเกณฑ์ไทย (ค่าเฉลี่ย 24 ชม.) — ใช้กับค่าสูงสุดของวันแบบหยาบ ๆ เพื่อคำแนะนำประจำวัน
    if value <= 25:
        return 'อากาศดี'
    if value <= 37.5:
        return 'ปานกลาง'
    if value <= 75:
        return 'เริ่มมีผลต่อสุขภาพ'
    return 'มีผลต่อสุขภาพ'

# รอบ 23 ข้อ 4(ค) — แปลง PM2.5 (µg/m³) เป็น "≈AQI" แบบคร่าว ๆ ไว้เทียบกับข่าว/เครื่องฟอกอากาศ
# เคสต้นเหตุ: บอทรายงานฝุ่นเป็น µg/m³ ตามเกณฑ์ไทยมาตลอด แต่ข่าวและเครื่องฟอกในบ้านโชว์เป็น AQI
# ตัวเลขสองสเกลเทียบกันตรง ๆ ไม่ได้จนผู้ใช้ต้องมาถามว่าตกลงอากาศดีหรือแย่ — รอบนี้จึงแนบ ≈AQI
# ต่อท้ายค่าฝุ่นทุกครั้ง แปลงด้วยการ interpolate เชิงเส้นระหว่างจุดตัดช่วงของ US AQI
# (12 µg/m³ ≈ AQI 50, 25 ≈ 78, 37.5 ≈ 106, 75 ≈ 161) เกินจุดสุดท้ายให้ยืดเส้นช่วงสุดท้ายต่อ
# เป็นค่าประมาณเพื่อการเปรียบเทียบเท่านั้น ไม่ใช่ AQI ทางการ (หมายเหตุรอบ 10 ยังยืน: ไม่ใช้ค่า
# us_aqi ดิบจาก API เพราะเคยไม่สอดคล้องกับ PM2.5 ของตัวเอง)
PM25_AQI_POINTS = [(0, 0), (12, 50), (25, 78), (37.5, 106), (75, 161)]

def pm25_to_aqi_approx(value):
    try:
        v = float(value)
    except (TypeError, ValueError):
        return None
    pts = PM25_AQI_POINTS
    if v <= pts[0][0]:
        return 0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        if v <= x2:
            return round(y1 + (y2 - y1) * (v - x1) / (x2 - x1))
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    return round(y1 + (y2 - y1) * (v - x1) / (x2 - x1))

def fetch_json_url(url, timeout=8):
    # เคสจริงรอบ 12 (31 ต.ค. 2569): Open-Meteo ตอบ 429 ตั้งแต่คำขอแรกของวันบน Render — ไม่ใช่บอทยิงถี่
    # แต่ IP ขาออกของ Render free เป็น IP ร่วมของ datacenter ที่ผู้เช่ารายอื่นใช้โควตาต่อ IP จนเต็ม (บทเรียน
    # เดียวกับ YouTube จาก IP datacenter ที่โดนบล็อก) มาตรการในชั้นนี้: เจอ 429 ให้รอ 3 วิแล้วลองซ้ำ 1 ครั้ง
    # รอบ 32: ขยาย retry เป็นสูงสุด 3 ครั้งแบบ backoff (รอ 3 วิ แล้ว 6 วิ) และครอบคลุม 5xx ด้วย —
    # เคสเช้า 2–3 ธ.ค. 2569 wttr.in (แหล่งสำรองคนละโครงสร้างพื้นฐาน) ตอบ 500 ในเช้าเดียวกับที่
    # Open-Meteo ตอบ 429 retry ครั้งเดียวแบบเดิมเอาไม่อยู่ทั้งสองทาง: โควตาต่อ IP ร่วมไม่ได้ว่างลง
    # ใน 3 วิเสมอไป และ 500 ของ wttr.in เป็นอาการชั่วคราวที่รอแล้วหายได้ — จำกัดเฉพาะ 429/5xx
    # เท่านั้น error แบบอื่น (4xx ถาวร ฯลฯ) ให้โยนทันทีเหมือนเดิม ไม่เสียเวลารอในทางที่ไม่มีวันหาย
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'family-line-bot'})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except urllib.error.HTTPError as e:
            if (e.code == 429 or 500 <= e.code < 600) and attempt < 2:
                time.sleep(3 * (attempt + 1))
                continue
            raise

WEATHER_CACHE = {}

# ===== รอบ 32 ข้อ 2: แคชอากาศลง bot_state ให้รอดข้าม deploy/รีสตาร์ต =====
# เคสเช้า 2–3 ธ.ค. 2569: deploy r31 (เช้า 2 ธ.ค.) ล้าง WEATHER_CACHE ในหน่วยความจำเกลี้ยง
# พอเช้า 3 ธ.ค. ทุกแหล่งอากาศล่มพร้อมกันอีก บอทไม่มีแคชเก่าให้ถอยเลย ส่วนอากาศของทักทาย
# จึงหายสนิท — ทั้งที่แคชฝุ่น PM2.5 รอดมาตั้งแต่รอบ 25 เพราะเก็บลงชีต bot_state ไว้แล้ว
# รอบนี้ใช้สูตรเดียวกันเป๊ะ: ดึงสดสำเร็จให้เขียนลง bot_state คู่กับหน่วยความจำทุกครั้ง
# (เก็บข้อความที่ประกอบเสร็จแล้ว + เวลาดึง) ชีตเขียนไม่ได้ก็แค่ข้าม ไม่ให้ล้มข้อความสด
WEATHER_CACHE_KEY_PREFIX = "weather_cache:"

def _read_weather_state_cache(name):
    # อ่านแคชอากาศจาก bot_state — คืน {'text', 'ts'} หรือ None (ไม่มี key/อ่านชีตไม่ได้/ข้อมูลเสีย)
    ok, raw = read_state_value(WEATHER_CACHE_KEY_PREFIX + name)
    if ok and raw:
        try:
            data = json.loads(raw)
            ts = datetime.fromisoformat(data['ts'])
            return {'text': data['text'], 'ts': ts}
        except Exception:
            pass
    return None

def _write_weather_state_cache(name, text, ts):
    write_state_value(WEATHER_CACHE_KEY_PREFIX + name,
                      json.dumps({'text': text, 'ts': ts.isoformat()}, ensure_ascii=False))

def _weather_from_open_meteo(name, lat, lon):
    # แหล่งหลัก: Open-Meteo — มีครบ อุณหภูมิ/ฝน/PM2.5
    try:
        base = f"latitude={lat}&longitude={lon}&timezone=Asia%2FBangkok&forecast_days=1"
        fc = fetch_json_url(f"https://api.open-meteo.com/v1/forecast?{base}&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max")
        daily = fc.get('daily') or {}
        tmax = (daily.get('temperature_2m_max') or [None])[0]
        tmin = (daily.get('temperature_2m_min') or [None])[0]
        rain = (daily.get('precipitation_probability_max') or [None])[0]
        if tmax is None or tmin is None:
            return None
        line = f"🌡 {name} วันนี้ {tmin:.0f}–{tmax:.0f}°C"
        if rain is not None:
            line += f" · โอกาสฝน {rain:.0f}%"
            if rain >= 60:
                line += " ☔ พกร่มด้วยนะครับ"
        # รอบ 25 ข้อ 1: ฟังก์ชันนี้คืนเฉพาะบรรทัดอากาศล้วนแล้ว — บรรทัดฝุ่น PM2.5 ถูกแยก
        # ไปดึงอิสระใน fetch_pm25_line และต่อท้ายที่ fetch_city_weather แทน (เดิมฝุ่นผูกอยู่
        # ในฟังก์ชันนี้ พอ forecast ล่มทั้งฟังก์ชันคืน None ฝุ่นตายตามไปด้วยทั้งที่ host ฝุ่น
        # เป็นคนละตัวกัน — เคสทักทายเช้า 11 พ.ย. 2569 ดูคอมเมนต์หัวส่วนของ fetch_pm25_line)
        return line
    except Exception as e:
        print(f"Weather fetch failed for {name}: {e}")
        return None

def _weather_from_wttr(name, lat, lon):
    # แหล่งสำรอง: wttr.in (คนละโครงสร้างพื้นฐานกับ Open-Meteo โอกาสโดนบล็อกพร้อมกันต่ำ)
    # ข้อจำกัด: แหล่งนี้ไม่มีข้อมูลฝุ่นในตัว — แต่ตั้งแต่รอบ 25 บรรทัดฝุ่นไม่ได้ผูกกับแหล่ง
    # อากาศอีกต่อไป fetch_city_weather จะดึงฝุ่นแยกต่างหากมาต่อท้ายให้ แม้วันที่อากาศ
    # ต้องมาจาก wttr.in ก็ตาม (เคส 11 พ.ย. 2569 ที่บรรทัดฝุ่นหายไปเฉย ๆ จะไม่เกิดซ้ำ)
    try:
        data = fetch_json_url(f"https://wttr.in/{lat},{lon}?format=j1")
        days = data.get('weather') or []
        if not days:
            return None
        today = days[0]
        tmax = float(today['maxtempC'])
        tmin = float(today['mintempC'])
        line = f"🌡 {name} วันนี้ {tmin:.0f}–{tmax:.0f}°C"
        rains = []
        for h in today.get('hourly') or []:
            try:
                rains.append(int(h.get('chanceofrain') or 0))
            except (TypeError, ValueError):
                pass
        if rains:
            line += f" · โอกาสฝน {max(rains)}%"
            if max(rains) >= 60:
                line += " ☔ พกร่มด้วยนะครับ"
        return line
    except Exception as e:
        print(f"wttr.in fetch failed for {name}: {e}")
        return None

# ===== รอบ 25 ข้อ 1: แยกการดึงฝุ่น PM2.5 ออกจากอากาศ + แคชค่าฝุ่นลง bot_state =====
# เคสจริงเช้า 11 พ.ย. 2569: ทักทาย 06:44 น. วันนั้น Open-Meteo ตอบ 429 รัว ๆ ทั้ง forecast
# และพยากรณ์หลายวัน (โควตาต่อ IP ของ datacenter ร่วมที่ผู้เช่ารายอื่นใช้จนเต็ม — บทเรียน
# เดิมตั้งแต่รอบ 12 ไม่ใช่บอทยิงถี่) โค้ดเดิมดึงฝุ่นต่อท้ายอยู่ใน _weather_from_open_meteo
# ฟังก์ชันเดียวกับอากาศ: พอ forecast ล่ม ฟังก์ชันคืน None ทั้งก้อน บอทถอยไปใช้ wttr.in
# ซึ่งให้อุณหภูมิ/ฝนได้แต่ไม่มีข้อมูลฝุ่น ผลคือทักทายวันนั้นตัวเลขอุณหภูมิครบ แต่บรรทัดฝุ่น
# หายไปเฉย ๆ ทั้งที่ฝุ่นคือข้อมูลที่บ้านนี้ถามหามากที่สุดช่วงหน้าหนาว (อาหนุ่ยเตรียมห้อง
# กันฝุ่น) และ host ฝุ่น (air-quality-api.open-meteo.com) เป็นคนละ host กับ forecast
# อาจไม่ได้ล่มตามไปด้วยซ้ำ — คนในกลุ่มเริ่มคุยเรื่องอากาศหนาวกันต่อในเช้านั้น และคาดว่า
# เรื่องฝุ่นจะตามมา เป็นจังหวะที่บอทควรมีตัวเลขให้พอดี
# ออกแบบ: (1) แยก fetch ฝุ่นเป็นฟังก์ชันอิสระ มี try ของตัวเอง — ล่มฝั่งไหนห้ามพาอีกฝั่งล่ม
# (2) fetch_city_weather เป็นคนประกอบข้อความ: อากาศจากแหล่งไหนก็ได้ที่สำเร็จ + บรรทัดฝุ่น
# ต่อท้าย (3) ค่าฝุ่นที่ดึงสำเร็จให้แคชลงชีต bot_state (ที่เก็บ state เดิมของรอบ 20)
# แยกตามเมืองพร้อมเวลาที่ดึงได้ — ดึงสดไม่สำเร็จและแคชอายุไม่เกิน 36 ชม. ให้แสดงค่าจากแคช
# พร้อมป้าย "(ค่าล่าสุดเมื่อ ...)" กำกับให้รู้ชัดว่าไม่ใช่ค่าสด เก่ากว่านั้นหรือไม่มีแคชเลย
# = ไม่แสดงบรรทัดฝุ่น (เงียบแบบเดิม ดีกว่าโชว์ตัวเลขเก่าจนคนเข้าใจผิดว่าวันนี้ฝุ่นหนัก/เบา)
PM25_CACHE_KEY_PREFIX = "pm25_cache:"
PM25_CACHE_MAX_AGE = timedelta(hours=36)

def _fetch_pm25_max(lat, lon):
    # ดึงเฉพาะค่าสูงสุดของ PM2.5 วันนี้จาก Open-Meteo air-quality — คืน float หรือ None
    # (กลืน error เองและพิมพ์ log ผู้เรียกไม่ต้องมี try ซ้อนอีกชั้น)
    try:
        base = f"latitude={lat}&longitude={lon}&timezone=Asia%2FBangkok&forecast_days=1"
        aq = fetch_json_url(f"https://air-quality-api.open-meteo.com/v1/air-quality?{base}&hourly=pm2_5")
        pm_values = [v for v in ((aq.get('hourly') or {}).get('pm2_5') or []) if v is not None]
        return max(pm_values) if pm_values else None
    except Exception as e:
        print(f"Air quality fetch failed: {e}")
        return None

AIR4THAI_URL = "http://air4thai.pcd.go.th/services/getNewAQI_JSON.php"

def _fetch_pm25_air4thai(lat, lon):
    # แหล่งสำรองคนละโครงสร้างพื้นฐาน: สถานีวัดของกรมควบคุมมลพิษ (Air4Thai)
    # คืน (value, ชื่อสถานี, วันที่, เวลา) ของสถานีที่ใกล้จุดที่ขอที่สุด หรือ None
    # (กลืน error เองและพิมพ์ log แบบเดียวกับ _fetch_pm25_max)
    # ชื่อฟิลด์พิกัดใน JSON ตอบกลับเคยเห็นทั้ง lat/long และ latitude/longitude
    # จึงลองทุกแบบที่รู้จัก สถานีที่แปลงค่าไม่ได้ให้ข้าม ไม่เดา
    # ตัดสถานีที่ไกลเกิน ~0.5 องศา (~55 กม.) ทิ้ง — ค่าฝุ่นของสถานีไกลไม่ใช่
    # ตัวแทนของเมืองที่ถาม โชว์ค่าผิดเมืองแย่กว่าไม่โชว์
    try:
        doc = fetch_json_url(AIR4THAI_URL)
        best = None
        for st in doc.get("stations") or []:
            try:
                slat = float(st.get("lat", st.get("latitude")))
                slon = float(st.get("long", st.get("longitude", st.get("lng"))))
                value = float((st.get("LastUpdate") or {}).get("PM25", {}).get("value"))
            except Exception:
                continue
            d2 = (slat - lat) ** 2 + (slon - lon) ** 2
            if d2 > 0.25:
                continue
            if best is None or d2 < best[0]:
                lu = st.get("LastUpdate") or {}
                best = (d2, value, st.get("nameTH") or st.get("areaTH") or "",
                        lu.get("date", ""), lu.get("time", ""))
        if best is None:
            return None
        return best[1], best[2], best[3], best[4]
    except Exception as e:
        print(f"Air4Thai fetch failed: {e}")
        return None

def _format_pm25_line_station(value, station, date_str, time_str):
    # ค่าจากสถานีวัดเป็นค่าณ เวลาวัดของสถานีนั้น ไม่ใช่ "สูงสุดวันนี้" แบบ
    # Open-Meteo — ห้ามใช้ฟอร์แมตเดียวกัน ไม่งั้นคนอ่านจะเข้าใจผิดว่าเป็นค่าสูงสุด
    # ของวัน จึงติดป้ายชื่อสถานี + เวลาวัดไว้ท้ายบรรทัดเสมอ
    aqi_txt = pm25_to_aqi_approx(value)
    aqi_part = f", ≈AQI {aqi_txt}" if aqi_txt is not None else ""
    when = f" {time_str} น." if time_str else ""
    line = f"   ฝุ่น PM2.5 {value:.0f} µg/m³ ({pm25_level_text(value)}{aqi_part}) · สถานี{station}{when}"
    if value > 37.5:
        line += " 😷 ออกนอกบ้านใส่หน้ากากนะครับ"
    return line

def _format_pm25_line(pm_max, stale_ts=None):
    # ประกอบบรรทัดฝุ่นรูปแบบเดียวกับที่ทักทายใช้มาตลอด (µg/m³ + ระดับเกณฑ์ไทยจาก
    # pm25_level_text + ≈AQI ของรอบ 23 ข้อ 4(ค) จาก pm25_to_aqi_approx — ไม่เปลี่ยนเกณฑ์)
    # stale_ts ไม่เป็น None แปลว่าค่านี้มาจากแคช: ติดป้ายวัน/เวลาที่ดึงได้ไว้ท้ายบรรทัด
    aqi_txt = pm25_to_aqi_approx(pm_max)
    aqi_part = f", ≈AQI {aqi_txt}" if aqi_txt is not None else ""
    line = f"   ฝุ่น PM2.5 สูงสุด {pm_max:.0f} µg/m³ ({pm25_level_text(pm_max)}{aqi_part})"
    if stale_ts is not None:
        line += f" (ค่าล่าสุดเมื่อ {stale_ts.strftime('%d/%m %H:%M')} น.)"
    if pm_max > 37.5:
        line += " 😷 ออกนอกบ้านใส่หน้ากากนะครับ"
    return line

def fetch_pm25_line(name, lat, lon):
    # คืนบรรทัดฝุ่นของเมืองนั้น หรือ None ถ้าไม่มีค่าที่ใช้ได้ (ดึงสดไม่ได้ + แคชไม่มี/เก่าเกิน)
    # ดึงสดสำเร็จ → เขียนทับแคชใน bot_state ทุกครั้ง (แคชเก็บ "ค่าล่าสุดที่เคยดึงได้จริง"
    # ไม่ใช่ค่าเฉลี่ย/ค่าประมาณ) ชีตเขียนไม่ได้ก็แค่ข้าม บรรทัดฝุ่นสดยังส่งได้ตามปกติ
    # รอบ 28: ระหว่าง "ดึงสด Open-Meteo" กับ "แคช" มีชั้น Air4Thai คั่นอยู่
    # (ค่าปัจจุบันของสถานีใกล้สุด ติดป้ายสถานี) — ดู _fetch_pm25_air4thai
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    pm_max = _fetch_pm25_max(lat, lon)
    if pm_max is not None:
        write_state_value(PM25_CACHE_KEY_PREFIX + name,
                          json.dumps({'value': pm_max, 'ts': now.isoformat()}, ensure_ascii=False))
        return _format_pm25_line(pm_max)
    # รอบ 28: ดึงสดจาก Open-Meteo ไม่ได้ อย่าเพิ่งถอยไปแคช — ลอง Air4Thai ก่อน
    # ค่าสถานีวัดจริงตอนนี้ดีกว่าค่าสูงสุดเก่าจากแคช แต่ความหมายของค่าต่างกัน
    # (ค่าปัจจุบันของสถานี ไม่ใช่สูงสุดของวัน) จึงไม่เขียนลงแคช pm25
    station = _fetch_pm25_air4thai(lat, lon)
    if station is not None:
        return _format_pm25_line_station(*station)
    ok, raw = read_state_value(PM25_CACHE_KEY_PREFIX + name)
    if ok and raw:
        try:
            data = json.loads(raw)
            ts = datetime.fromisoformat(data['ts']).astimezone(tz)
            value = float(data['value'])
            if now - ts <= PM25_CACHE_MAX_AGE:
                print(f"PM2.5 live fetch failed for {name} — serving bot_state cache from {ts}")
                return _format_pm25_line(value, stale_ts=ts)
        except Exception:
            pass
    return None

def fetch_city_weather(name, lat, lon):
    # จุดเรียกเดียวของทั้งทักทายเช้าและถามอากาศระหว่างวัน — ชั้นแคช + สลับแหล่ง (รอบ 12 จากเคส 429 บน Render):
    # แคช 60 นาทีทำให้คำถามซ้ำ ๆ ไม่ยิง API เลย และถ้าทุกแหล่งล่มพร้อมกัน ให้ใช้ค่าแคชเก่าของวันนั้นแทนตอบว่าไม่มีข้อมูล
    # รอบ 25 ข้อ 1: บรรทัดฝุ่นไม่ได้ฝังอยู่ในข้อความของแหล่งอากาศอีก — ดึงแยกผ่าน
    # fetch_pm25_line แล้วต่อท้ายที่นี่ อากาศจะมาจาก Open-Meteo หรือ wttr.in ก็ได้
    # บรรทัดฝุ่นเหมือนกัน (และถ้าฝุ่นดึงสดไม่ได้แต่มีแคชใน bot_state ก็ยังได้บรรทัดฝุ่น
    # พร้อมป้ายเวลา แทนที่จะหายไปทั้งบรรทัดแบบเคส 11 พ.ย. 2569)
    # รอบ 32 ข้อ 2+3: เคสเช้า 2–3 ธ.ค. 2569 ทักทายไม่มีทั้งอากาศและฝุ่น 2 เช้าติด — ต้นเหตุ
    # ซ้อนกัน 3 ชั้น (Open-Meteo 429 + wttr.in 500 + deploy ล้างแคชหน่วยความจำ ดูหัวข้อ
    # รอบ 32 ข้อ 2) แต่ชั้นที่ทำให้ "ฝุ่นหายตามไปด้วย" คือโครงสร้างของฟังก์ชันนี้เอง:
    # fetch_pm25_line เดิมถูกเรียกเฉพาะในกิ่งที่อากาศสำเร็จ ทั้งที่ฝุ่นมีแหล่งของตัวเอง
    # (Open-Meteo AQ คนละ host / Air4Thai / แคช bot_state 36 ชม.) ที่ไม่ได้ล่มตามไปด้วย
    # รอบนี้จึง (1) ดึงบรรทัดฝุ่นอิสระทุกครั้ง ไม่รอผลอากาศ (2) แคชยังสดจาก bot_state
    # (อายุ < 60 นาที) ให้ใช้เลยโดยไม่ยิง API — deploy กลางคันแล้วไม่ต้องเสี่ยงชน 429 ซ้ำ
    # (3) ทุกแหล่งล่มให้เสิร์ฟแคช "ของวันนี้" จากหน่วยความจำหรือ bot_state ชั้นไหนก็ได้ที่
    # เหลืออยู่ พร้อมป้ายเวลาข้อมูลท้ายข้อความ — แคชข้ามวันไม่เสิร์ฟเด็ดขาด เพราะข้อความ
    # เขียนว่า "วันนี้" การโชว์ตัวเลขของเมื่อวานเป็นของวันนี้คือบอทโกหกสมาชิก แย่กว่าไม่มี
    # บรรทัดอากาศ (บทเรียนเดียวกับกฎ "วันนี้ไม่มีนัดหมาย" ที่ต้องมีธงอ่านปฏิทินสำเร็จค้ำ)
    # (4) ไม่มีแคชของวันนี้เลย ให้คืนเฉพาะบรรทัดฝุ่นถ้าดึงได้ ทักทาย/คำตอบอากาศอย่างน้อย
    # ยังมีข้อมูลฝุ่นซึ่งเป็นเรื่องที่บ้านถามหามากที่สุดช่วงหน้าฝุ่น
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    cached = WEATHER_CACHE.get(name)
    if cached and (now - cached['ts']) < timedelta(minutes=60):
        return cached['text']
    state_cached = _read_weather_state_cache(name)
    if state_cached and (now - state_cached['ts'].astimezone(tz)) < timedelta(minutes=60):
        WEATHER_CACHE[name] = state_cached
        return state_cached['text']
    text = _weather_from_open_meteo(name, lat, lon) or _weather_from_wttr(name, lat, lon)
    dust_line = fetch_pm25_line(name, lat, lon)
    if text:
        if dust_line:
            text = text + "\n" + dust_line
        WEATHER_CACHE[name] = {'text': text, 'ts': now}
        _write_weather_state_cache(name, text, now)
        return text
    stale = cached or state_cached
    if stale and stale['ts'].astimezone(tz).date() == now.date():
        print(f"Weather sources down for {name} — serving stale cache from {stale['ts']}")
        return stale['text'] + f" (ข้อมูลอากาศล่าสุดเมื่อ {stale['ts'].astimezone(tz).strftime('%H:%M')} น.)"
    if dust_line:
        print(f"Weather sources down for {name} — serving dust line only")
        return dust_line
    return None

# ===== รอบ 23 ข้อ 4(ก)(ข): พยากรณ์หลายวัน + บรรทัด "วันแห้งสุด" =====
# ที่มา: ชุดหน้าหนาวที่จอดค้างไว้ตั้งแต่ก่อน r22 — ทักทายเช้าเดิมโชว์อากาศแค่วันนี้วันเดียว
# ทั้งที่คำถามยอดฮิตของบ้านช่วงหน้าหนาวคือ "ช่วงนี้วันไหนฝนน้อยสุด จะได้วางแผน" บอทตอบไม่ได้
# รอบนี้เพิ่ม 2 อย่างโดยไม่แตะโครงทักทายเดิม: (ก) ทักทายเช้าเติมบรรทัดย่อ "พรุ่งนี้/มะรืนนี้"
# ต่อท้ายอากาศวันนี้ของแต่ละเมือง (ข) ถ้าคำถามอากาศเป็น "ช่วงวัน" ให้ตอบรายวัน + แนะนำวันแห้งสุด
# แหล่งข้อมูล: Open-Meteo แหล่งเดียว (ตัวสำรอง wttr.in โครงข้อมูลรายวันไม่เข้ากับชั้นนี้
# และอากาศหลายวันไม่ใช่ข้อมูลวิกฤต — ดึงไม่ได้ก็ข้ามเงียบ ๆ ทักทาย/คำตอบวันนี้ยังทำงานเดิม)
WEATHER_FC_CACHE = {}

def _forecast_day_label(d, idx):
    if idx == 0:
        return 'วันนี้'
    if idx == 1:
        return 'พรุ่งนี้'
    if idx == 2:
        return 'มะรืนนี้'
    return f"{THAI_WEEKDAYS[d.weekday()].replace('วัน', '')} {d.day}/{d.month}"

def fetch_city_forecast_days(name, lat, lon, days=3):
    # คืน list ของ {'label', 'tmin', 'tmax', 'rain'} เรียงจากวันนี้ หรือ None ถ้าดึงไม่ได้
    # แคช 60 นาทีแบบเดียวกับ fetch_city_weather กันยิง API ซ้ำเวลาถามกันหลายคนในเช้าเดียว
    cache_key = f"{name}:{days}"
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    cached = WEATHER_FC_CACHE.get(cache_key)
    if cached and (now - cached['ts']) < timedelta(minutes=60):
        return cached['days']
    try:
        fc = fetch_json_url(
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&timezone=Asia%2FBangkok&forecast_days={days}"
            f"&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max")
        daily = fc.get('daily') or {}
        times = daily.get('time') or []
        tmaxs = daily.get('temperature_2m_max') or []
        tmins = daily.get('temperature_2m_min') or []
        rains = daily.get('precipitation_probability_max') or []
        out = []
        for i, t in enumerate(times):
            if i >= len(tmaxs) or i >= len(tmins) or tmaxs[i] is None or tmins[i] is None:
                continue
            d = datetime.fromisoformat(t).date()
            out.append({'label': _forecast_day_label(d, i), 'date': d,
                        'tmin': tmins[i], 'tmax': tmaxs[i],
                        'rain': rains[i] if i < len(rains) else None})
        if out:
            WEATHER_FC_CACHE[cache_key] = {'days': out, 'ts': now}
            return out
    except Exception as e:
        print(f"Multiday forecast fetch failed for {name}: {e}")
    if cached:
        return cached['days']
    return None

def fetch_city_forecast_brief(name, lat, lon):
    # บรรทัดย่อพยากรณ์ "พรุ่งนี้ + มะรืนนี้" สำหรับแนบท้ายอากาศวันนี้ในทักทายเช้า (ข้อ 4ก)
    # คืน None ถ้าดึงไม่ได้ — ทักทายจะสั้นเท่าเดิม ไม่พัง
    days = fetch_city_forecast_days(name, lat, lon, days=3)
    if not days or len(days) < 2:
        return None
    parts = []
    for d in days[1:3]:
        seg = f"{d['label']} {d['tmin']:.0f}–{d['tmax']:.0f}°C"
        if d['rain'] is not None:
            seg += f" ฝน {d['rain']:.0f}%"
        parts.append(seg)
    return "   ↳ " + " · ".join(parts)

WEATHER_RANGE_CUES = ('ช่วง', 'สัปดาห์', 'อาทิตย์นี้', 'หลายวัน', 'วันไหน', 'แห้ง', 'ฝนน้อย', 'ไม่ตก',
                      'อาทิตย์หน้า', 'อาทิตย์ถัดไป')

def is_weather_range_question(text):
    # ข้อ 4(ข): คำถามอากาศแบบ "ช่วงวัน" — มีคำใบ้ช่วง/การเปรียบเทียบวัน ถึงจะเข้าทางคำตอบรายวัน
    # รอบ 26 ข้อ 6: เติม 'อาทิตย์หน้า'/'อาทิตย์ถัดไป' — เคสจริง 14 พ.ย. 2569 อานุกถาม
    # "@Bot ดูสภาพอากาศอาทิตย์หน้าให้หน่อยว่าที่บ้านเชียงใหม่ จะมีฝนไหม" แต่รายการคำใบ้เดิมมีแค่
    # 'อาทิตย์นี้' กับ 'สัปดาห์' (ซึ่งครอบ "สัปดาห์หน้า" ให้อยู่แล้ว) คำว่า "อาทิตย์หน้า" เปล่า ๆ
    # จึงไม่ชนสักคำ ตัวตรวจคืน False บอทหลุดไปตอบพยากรณ์ "วันนี้" อย่างเดียวทั้งที่
    # answer_weather_range พร้อมใช้มาตั้งแต่รอบ 23 — อานุกบ่นในกลุ่มว่าถามอาทิตย์หน้าไม่ใช่วันนี้
    t = text or ''
    return any(c in t for c in WEATHER_RANGE_CUES)

def answer_weather_range(text):
    # ตอบอากาศรายวัน 7 วัน + บรรทัดแนะนำ "วันแห้งสุด" ของแต่ละเมือง (โอกาสฝนต่ำสุด เสมอกันเอาวันที่ใกล้สุด)
    # คืน None ถ้าดึงข้อมูลไม่ได้เลย ผู้เรียกจะถอยไปตอบแบบวันนี้ตามเดิม
    asked = [c for c in WEATHER_CITIES if c[0] in text] or WEATHER_CITIES
    now_str = datetime.now(pytz.timezone('Asia/Bangkok')).strftime('%H:%M')
    lines = [f"🌤 พยากรณ์ 7 วันข้างหน้า (ข้อมูลเวลา {now_str} น.)"]
    got = False
    for cname, clat, clon in asked:
        days = fetch_city_forecast_days(cname, clat, clon, days=7)
        if not days:
            continue
        got = True
        lines.append(f"📍 {cname}")
        for d in days:
            rain_txt = f"ฝน {d['rain']:.0f}%" if d['rain'] is not None else "ฝน -"
            lines.append(f"• {d['label']}: {d['tmin']:.0f}–{d['tmax']:.0f}°C · {rain_txt}")
        with_rain = [d for d in days if d['rain'] is not None]
        if with_rain:
            driest = min(with_rain, key=lambda d: d['rain'])
            lines.append(f"💡 วันแห้งสุดของ{cname}ช่วงนี้: **{driest['label']}** (โอกาสฝน {driest['rain']:.0f}%) ครับ")
    return "\n".join(lines) if got else None

WEATHER_KEYWORDS = ('อากาศ', 'พยากรณ์', 'ฝุ่น', 'pm2.5', 'PM2.5')
WEATHER_QUESTION_CUES = ('ไหม', 'มั้ย', 'เท่าไร', 'เท่าไหร่', 'เป็นไง', 'ยังไง', 'กี่องศา', 'ฝนตก', '?', 'เช็ก', 'เช็ค', 'ดูให้', 'บอกหน่อย')

def is_weather_question(text):
    # ประตูคำถามอากาศแบบ deterministic (รอบ 11 — นายถามเพิ่มว่า "ถามพยากรณ์ล่าสุดตอนนั้นเลยได้ไหม ไม่ต้องรอรอบเช้า"):
    # ต้องมีคำเรื่องอากาศ/ฝุ่น และมีสัญญาณคำถาม หรือข้อความสั้นมาก (เช่นพิมพ์แค่ "อากาศ" / "ฝุ่นเชียงใหม่")
    # บทเรียนที่ระวัง: ประโยคบอกเล่าในวงคุยครอบครัว เช่น "วันนี้อากาศดีจังเลยเนอะ" ต้องไม่โดนบอทแทรกตอบ
    # ขอบเขตฉบับนี้: ตอบพยากรณ์ "วันนี้" เท่านั้น (พรุ่งนี้ยังไม่อยู่ในประตู จะได้ไม่ตอบผิดวัน)
    t = (text or '').strip()
    if not any(k in t for k in WEATHER_KEYWORDS):
        return False
    return len(t) <= 10 or any(c in t for c in WEATHER_QUESTION_CUES)

def overnight_trip_info(description):
    # รอบ 45: อ่านแท็ก [overnight-trip:person=..;kind=..;depart=..;return=..;
    # nights=..;rpart=..] ที่โฟลว์ประกาศนอนค้างฝังไว้ใน description คืน dict
    # หรือ None ถ้าไม่ใช่อีเวนต์นอนค้าง — สรุปเช้าใช้ตัดสินบรรทัดของแต่ละวัน
    m = re.search(r'\[overnight-trip:([^\]]+)\]', description or '')
    if not m:
        return None
    info = {}
    for part in m.group(1).split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            info[k.strip()] = v.strip()
    try:
        info['depart_date'] = datetime.strptime(info['depart'], '%Y-%m-%d').date()
        info['return_date'] = datetime.strptime(info['return'], '%Y-%m-%d').date()
        info['nights'] = int(info.get('nights') or
                               (info['return_date'] - info['depart_date']).days)
    except Exception:
        return None
    info.setdefault('person', 'ผู้ประกาศ')
    info.setdefault('kind', 'เดินทาง')
    return info


def overnight_morning_line(description, today, section):
    # รอบ 45 (นายเคาะจังหวะเย็น 15 ธ.ค. 2569 จากเคสอาหนุ่ยไปสัมมนาเสาร์-อาทิตย์):
    # ประกาศนอนค้างเล่าในสรุปเช้ากลุ่ม 3 จังหวะโดยไม่ใช้ push กลุ่มเลย —
    # วันก่อนไป (หัวข้อพรุ่งนี้ต้องเตรียม): พรุ่งนี้อาหนุ่ยไม่อยู่ บ้านวางแผนดูแลกัน
    # วันไป: สุดสัปดาห์นี้/วันนี้อาหนุ่ยไม่อยู่  วันกลับ: วันนี้อาหนุ่ยกลับบ้าน
    # คืน '' = อีเวนต์นอนค้างแต่ไม่ใช่วันที่ต้องเล่าในหัวข้อนี้ (ให้ผู้เรียกข้าม
    # บรรทัดทั่วไป ไม่โชว์ชื่ออีเวนต์ดิบซ้ำ) คืน None = ไม่ใช่อีเวนต์นอนค้าง
    info = overnight_trip_info(description)
    if not info:
        return None
    person, kind, nights = info['person'], info['kind'], info['nights']
    ret_label = THAI_WEEKDAYS[info['return_date'].weekday()] + (info.get('rpart') or '')
    if section == 'tomorrow':
        if info['depart_date'] == today + timedelta(days=1):
            return (f"• พรุ่งนี้{person}ไม่อยู่ครับ ไป{kind} นอนค้าง {nights} คืน "
                    f"กลับ{ret_label} — วางแผนดูแลกันไว้ครับ")
        return ''
    if today == info['depart_date']:
        if info['depart_date'].weekday() == 5:  # ไปวันเสาร์ = ไม่อยู่ทั้งสุดสัปดาห์
            return (f"• สุดสัปดาห์นี้{person}ไม่อยู่ครับ ไป{kind} นอนค้าง {nights} คืน "
                    f"กลับ{ret_label}")
        return (f"• วันนี้{person}ไป{kind} นอนค้าง {nights} คืน กลับ{ret_label} "
                f"— ช่วงนี้{person}ไม่อยู่ครับ")
    if today == info['return_date']:
        return f"• วันนี้{person}กลับบ้านครับ (ไป{kind} นอนค้าง {nights} คืน)"
    if info['depart_date'] < today < info['return_date']:
        return f"• {person}ยังไม่อยู่ครับ ไป{kind} กลับ{ret_label}"
    return ''


def tomorrow_prep_entries(now):
    # คืน (บรรทัด, event ID ที่แสดงจริง) — รอบ 23 ข้อ 3: เดิมฟังก์ชันนี้คืนแค่บรรทัดข้อความ
    # ตัวเตือนจึงไม่รู้ว่าอีเวนต์ "พรุ่งนี้" ตัวไหนถูกทักทายเล่าไปแล้วบ้าง ต่างจากหัวข้อวันนี้
    # ที่มี ID ตั้งแต่รอบ 22 ผลคือเตือนล่วงหน้า 1 วันยังยิงซ้ำได้ (เคสไฟล์ท SL507 ด้านล่าง)
    # รอบนี้แยกเป็นตัวคืน entries ตามแพตเทิร์น today_schedule_entries/today_schedule_lines
    # ชื่อเดิม tomorrow_prep_lines ยังอยู่เป็น wrapper ให้โค้ดเดิมเรียกต่อได้
    # หัวข้อ "พรุ่งนี้ต้องเตรียม" ในทักทายเช้า (รอบ 17 — พัฒนาต่อจาก tomorrow_wan_phra_line ของรอบ 14):
    # ที่มาเดิมของวงนี้คือเคส 2 พ.ย. 2569 ที่ push เตือนวันพระล่วงหน้า 1 วันหลุดเงียบ ๆ ทักทายเช้า (reply ฟรี)
    # จึงรับหน้าที่เตือนเตรียมของแทนมาตั้งแต่รอบ 14 — รอบ 17 นายขยายจาก "เฉพาะวันพระ" เป็นรายการเตรียมตัว
    # ของพรุ่งนี้ทุกเรื่อง (ฟีดแบ็กครอบครัว 3 พ.ย. 2569: ให้สรุปเช้าอันเดียวบอกครบ ทั้งอากาศ/ฝุ่น สิ่งที่ต้อง
    # เตรียมวันนี้ และนัดของพรุ่งนี้) และนายสั่งแยกความหมายให้ชัด: บรรทัดในหัวข้อนี้แปลว่า "พรุ่งนี้มีเรื่องนี้
    # วันนี้คือวันเตรียม" เช่น พรุ่งนี้วันพระ = วันนี้ซื้อดอกไม้เตรียมไว้ ส่วนวันพระจริงจะไปโผล่ในหัวข้อ
    # "วันนี้ต้องทำ" ของเช้าวันนั้นแทน ไม่ปนกันอีก (เคสสับสนจริงจาก push เช้า 3 พ.ย. 2569)
    # กติกาเดียวกับสรุปวันนี้: ตัดงานประจำ "เปิดไฟหน้าบ้าน", แสดงสูงสุด 5 รายการ,
    # คืน [] เมื่อไม่มีอะไรต้องเตรียม/อ่านปฏิทินไม่ได้ (ห้ามทำให้ทักทายเช้าพัง)
    try:
        service = get_calendar_service()
        day_start = (now + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        items = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            start_str = (e.get('start') or {}).get('dateTime')
            if not summary or not start_str:
                continue  # ข้ามอีเวนต์ทั้งวัน (ไม่มีเวลาเริ่ม)
            if 'เปิดไฟ' in summary:
                continue  # งานประจำทุกวัน ไม่ต้องเตรียมอะไร
            # รอบ 45: อีเวนต์นอนค้างที่เริ่มพรุ่งนี้เล่าในหัวข้อนี้ว่าใครจะไม่อยู่
            # (เคสอาหนุ่ยสัมมนา: เช้าวันศุกร์บ้านต้องรู้ว่าพรุ่งนี้อาหนุ่ยไม่อยู่)
            ov_line = overnight_morning_line(e.get('description', ''), now.date(), 'tomorrow')
            if ov_line:
                items.append((ov_line, e.get('id')))
                continue
            if ov_line == '':
                continue  # นอนค้างแต่ไม่ใช่วันไปของพรุ่งนี้ — วันกลับสรุปเช้าวันนั้นเล่าเอง
            if is_announce_personal_only(e.get('description', '')):
                continue  # รอบ 44: รายการเตือนส่วนตัวไม่ประกาศในสรุปกลุ่ม
            start_dt = datetime.fromisoformat(start_str).astimezone(now.tzinfo)
            hhmm = start_dt.strftime('%H:%M')
            if 'วันพระ' in summary:
                items.append(("• พรุ่งนี้วันพระ — วันนี้ซื้อดอกไม้/ของไหว้เตรียมไว้ครับ", e.get('id')))
            elif 'น้ำดื่มมาส่ง' in summary:
                items.append((f"• พรุ่งนี้น้ำดื่มมาส่ง {hhmm} น. — เตรียมถังเปล่าไว้ครับ", e.get('id')))
            else:
                line = f"• พรุ่งนี้ {hhmm} น. {summary}"
                # รอบ 29 ข้อ E(4): พับรายละเอียดสำคัญต่อท้ายแบบเดียวกับหัวข้อวันนี้ —
                # หัวข้อ "พรุ่งนี้ต้องเตรียม" คือที่ที่ข้อมูลเตรียมตัวต้องโผล่ที่สุด
                for _dl in event_detail_lines(e.get('description', '') or ''):
                    line += f"\n ↳ {_dl}"
                items.append((line, e.get('id')))
        lines = [line for line, _ in items[:5]]
        ids = [eid for _, eid in items[:5] if eid]
        if len(items) > 5:
            lines.append(f"• …และอีก {len(items) - 5} รายการครับ")
        return lines, ids
    except Exception as e:
        print(f"Tomorrow prep check failed: {e}")
        return [], []

def tomorrow_prep_lines(now):
    # ชื่อเดิมที่โค้ดรอบ 17–22 เรียกใช้ — คืนเฉพาะบรรทัดข้อความ (ID อยู่ที่ tomorrow_prep_entries)
    return tomorrow_prep_entries(now)[0]

def _today_schedule_entries(now):
    # สรุปกำหนดการ "วันนี้" แนบท้ายทักทายเช้า (รอบ 15 — นายเสนอเอง 2 พ.ย. 2569 หลังเห็น log เช้าวันเดียวกัน:
    # "ถ้ามีใครทักตอนเช้า ให้บอกสรุปหมายกำหนดการวันนี้ออกมาเลย แล้วพอถึงเวลาก็เตือนซ้ำตามปกติ")
    # หลักคิดเดิม: สองวงทำคนละหน้าที่ — สรุปเช้าไว้ "วางแผนวัน" ส่วนเตือนตามเวลาไว้ "กันลืมจังหวะจริง"
    # (อัปเดตรอบ 22: หลักสองวงยังอยู่ แต่ตัวเตือนจะไม่ยิงซ้ำสำหรับ "งานทั่วไปที่อยู่ใน list เช้าแล้ว"
    # อีก เพราะฟีดแบ็กครอบครัวคือมันรกในวันงานซ้อน — ฟังก์ชันนี้จึงคืน (บรรทัด, event ID ที่แสดงจริง)
    # ให้ผู้เรียกบันทึก ID ลง state ตัวเตือนจะข้ามเฉพาะ ID เหล่านั้นและเฉพาะเตือนธรรมดา [30] นาที
    # ส่วนประเภทยกเว้น — หาหมอ/เตือนหลายชั้นที่สมาชิกสั่งไว้ — ยังยิงตามปกติตามหลักกันลืมเดิม)
    # กติกากรอง (กันสรุปกลายเป็นขยะจนคนเลิกอ่าน):
    # - รอบ 46 แก้กฎเดิมที่ตัดงานประจำ "เปิดไฟหน้าบ้าน 18:30" ออกทั้งหมด:
    #   เคสจริงเช้า 16 ธ.ค. 2569 อาหนุ่ยถามในกลุ่ม "วันนี้มีนัดหมายอะไรบ้าง"
    #   บอทตอบมีเปิดไฟหน้าบ้าน 18:30 น. แต่นาทีถัดมาสรุปทักทายเช้าบอก
    #   "วันนี้ไม่มีนัดหมายครับ" เพราะสรุปเช้าตัดเปิดไฟทิ้ง — สองข้อความติดกัน
    #   ขัดกันเองจนอาหนุ่ยพิมพ์ 555 รอบนี้จึงแสดงบรรทัดเปิดไฟในหัวข้อ
    #   "วันนี้ต้องทำ" ให้ตรงกับคำตอบถามนัดเสมอ แต่ไม่ใส่ event ID ของมันลง
    #   listed_ids เพราะเตือนเปิดไฟยิงตรงหาอากง (รอบ 19) ต้องไม่ถูกกฎข้าม
    #   เตือนซ้ำของทักทายเช้ากลืนไป
    # - รายการที่จบไปแล้วก่อนเวลาทัก ไม่แสดง (เช็คจากเวลาสิ้นสุด) ยกเว้น "วันพระ" ซึ่งสำคัญทั้งวัน
    #   (วันพระเริ่ม 06:30 แต่คนทักเช้าแรกอาจมาหลังนั้น ยังต้องเห็น)
    # - แสดงสูงสุด 5 รายการ เกินนั้นสรุปเป็น "และอีก N รายการ" กันข้อความยาวเกิน
    # คืน [] เมื่อไม่มีอะไรต้องบอก/อ่านปฏิทินไม่ได้ — ผู้เรียกจะไม่เติมหัวข้อเลย (ห้ามทำให้ทักทายเช้าพัง)
    try:
        service = get_calendar_service()
        day_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        res = service.events().list(
            calendarId=FAMILY_CALENDAR_ID,
            timeMin=day_start.isoformat(),
            timeMax=day_end.isoformat(),
            singleEvents=True,
            orderBy='startTime'
        ).execute()
        entries = []
        light_lines = []
        for e in res.get('items', []):
            summary = (e.get('summary') or '').strip()
            start_str = (e.get('start') or {}).get('dateTime')
            if not summary or not start_str:
                continue  # ข้ามอีเวนต์ทั้งวัน (ไม่มีเวลาเริ่ม)
            start_dt = datetime.fromisoformat(start_str).astimezone(now.tzinfo)
            if 'เปิดไฟ' in summary:
                # รอบ 46: เก็บเป็นบรรทัดท้ายหัวข้อวันนี้ (ดูคอมเมนต์หัวฟังก์ชัน)
                # แสดงเฉพาะที่ยังไม่จบ และไม่ผูก ID เข้า listed_ids
                end_str = (e.get('end') or {}).get('dateTime')
                if not end_str or datetime.fromisoformat(end_str).astimezone(now.tzinfo) > now:
                    light_lines.append(f"• {start_dt.strftime('%H:%M')} น. {summary}ครับ")
                continue
            if is_announce_personal_only(e.get('description', '')):
                continue  # รอบ 44: รายการเตือนส่วนตัวไม่ประกาศในสรุปกลุ่ม
            end_str = (e.get('end') or {}).get('dateTime')
            # รอบ 45: อีเวนต์นอนค้างจบเที่ยงวันกลับ ทักเช้าหลังเที่ยงยังต้องเห็น
            # บรรทัด "วันนี้กลับบ้าน" จึงยกเว้นตัวตัดรายการจบแล้วแบบเดียวกับวันพระ
            if end_str and 'วันพระ' not in summary and '[overnight-trip:' not in (e.get('description', '') or ''):
                if datetime.fromisoformat(end_str).astimezone(now.tzinfo) <= now:
                    continue  # จบไปแล้วก่อนคนทักเช้า ไม่ต้องเล่าซ้ำ
            # รอบ 17: เขียนเป็น "สิ่งที่ต้องทำ" ไม่ใช่แค่ชื่ออีเวนต์ลอย ๆ — วันพระของวันนี้ต้องตัดท้าย
            # "(ซื้อดอกไม้เตรียมไว้)" ออก เพราะการซื้อเป็นงานของ "เมื่อวาน" ที่หัวข้อพรุ่งนี้ต้องเตรียม
            # บอกไปแล้ว (เคสจริงเช้า 3 พ.ย. 2569: push วันพระยังพ่วงประโยคซื้อดอกไม้ในวันพระจริง
            # คนอ่านเลยแยกไม่ออกว่าวันไหนซื้อ วันไหนไหว้) ส่วนน้ำดื่มมาส่งให้บอกการเตรียมถัง/เงินไว้เลย
            # เพราะอาหนุ่ยต้องเตรียมก่อนรถมาถึง (ประวัติส่งจริง: 7 ถัง 210 บาททุก 14 วัน)
            # รอบ 45: บรรทัดนอนค้างตามวัน (วันไป/ระหว่างไม่อยู่/วันกลับ) แทน
            # บรรทัดชื่ออีเวนต์ดิบ — บ้านอ่านแล้วรู้ทันทีว่าใครไม่อยู่หรือกลับวันนี้
            ov_line = overnight_morning_line(e.get('description', ''), now.date(), 'today')
            if ov_line:
                entries.append((ov_line, e.get('id')))
            elif ov_line == '':
                continue
            elif 'วันพระ' in summary:
                clean = ' '.join(summary.replace('(ซื้อดอกไม้เตรียมไว้)', '').split())
                entries.append((f"• {start_dt.strftime('%H:%M')} น. {clean} — วันนี้วันพระครับ", e.get('id')))
            elif 'น้ำดื่มมาส่ง' in summary:
                entries.append((f"• {start_dt.strftime('%H:%M')} น. {summary} — เตรียมถังเปล่ากับเงินไว้ครับ", e.get('id')))
            else:
                line = f"• {start_dt.strftime('%H:%M')} น. {summary}"
                # รอบ 29 ข้อ E(4): พับรายละเอียดสำคัญจาก description (เวลาออกบ้าน +
                # บรรทัดแรกของบล็อกขั้นตอน/รายละเอียดเพิ่มเติม) ต่อท้ายบรรทัดนัด —
                # คนอ่านสรุปเช้าจะเห็นสิ่งที่ต้องเตรียมโดยไม่ต้องเปิดปฏิทินขุดเอง
                for _dl in event_detail_lines(e.get('description', '') or ''):
                    line += f"\n ↳ {_dl}"
                entries.append((line, e.get('id')))
        lines = [line for line, _ in entries[:5]]
        ids = [eid for _, eid in entries[:5] if eid]
        if len(entries) > 5:
            lines.append(f"• …และอีก {len(entries) - 5} รายการครับ")
        # รอบ 46: บรรทัดเปิดไฟต่อท้ายเสมอ (ไม่นับรวมเพดาน 5 รายการ) —
        # วันที่มีแค่เปิดไฟ สรุปเช้าจะโชว์บรรทัดนี้แทน "วันนี้ไม่มีนัดหมาย"
        lines.extend(light_lines)
        return lines, ids, True
    except Exception as e:
        print(f"Today schedule check failed: {e}")
        return [], [], False

def today_schedule_entries(now):
    # ชื่อเดิมที่โค้ดรอบ 15–26 เรียกใช้ — คืน (บรรทัด, ID) เหมือนเดิมทุกอย่าง
    # รอบ 27: ตัวทำงานจริงคือ _today_schedule_entries ที่คืนธง ok เพิ่ม เพราะ
    # ทักทายเช้าต้องแยกให้ออกว่า "วันนี้ไม่มีนัดจริง" (อ่านปฏิทินสำเร็จ รายการว่าง)
    # กับ "อ่านปฏิทินไม่สำเร็จ" (รายการว่างเหมือนกัน) — สองอาการหน้าตาเหมือนกัน
    # แต่ความหมายตรงข้าม: บอกสมาชิกว่า "วันนี้ไม่มีนัดหมาย" ตอนที่แค่ดึงข้อมูล
    # พลาด จะกลายเป็นบอทโกหกทั้งกลุ่ม (บทเรียนเดียวกับกฎ "วันนี้ไม่มีนัดหมาย"
    # ของบอท Telegram ใน compose_morning)
    lines, ids, _ok = _today_schedule_entries(now)
    return lines, ids

def today_schedule_lines(now):
    # ชื่อเดิมที่โค้ดรอบ 15–21 เรียกใช้ — คืนเฉพาะบรรทัดข้อความ (ID รายการอยู่ที่ดี today_schedule_entries)
    return today_schedule_entries(now)[0]

def remembrance_line(now):
    # รอบ 40 (นายสั่ง 7 ธ.ค. 2569): บรรทัดรำลึกถึงคุณแม่สำหรับทักทายเช้า
    # คุณแม่จากไป 9 ก.ย. 2569 — วาระที่ต้องทักมี 2 วันเท่านั้น:
    # (1) ครบ 100 วัน 17 ธ.ค. 2569 (ครั้งเดียว ใช้เทียบวันที่เต็ม)
    # (2) ครบรอบวันจากไปทุกปี 9 ก.ย. (เทียบเฉพาะเดือน-วัน)
    # วันอื่นคืน None — ไม่มีการเตือนล่วงหน้าและไม่เพิ่ม push แยกตามที่นายสั่ง
    if now.strftime('%Y-%m-%d') == '2026-12-17':
        return '🕯️ วันนี้ครบ 100 วันของคุณแม่ครับ ขอร่วมรำลึกถึงคุณแม่ด้วยครับ'
    if now.strftime('%m-%d') == '09-09':
        return '🕯️ วันนี้เป็นวันครบรอบวันที่คุณแม่จากไปครับ ขอร่วมรำลึกถึงคุณแม่ด้วยครับ'
    return None


def compose_greeting_lines(now):
    # ประกอบข้อความทักทาย (วันนี้ต้องทำ + พรุ่งนี้ต้องเตรียม + อากาศ) ใช้ร่วมกัน 2 ทาง:
    # ทักทายปกติเมื่อมีคนทักเช้า (ตอบกลับ reply) และทักทายสำรองฝั่งตัวเตือน (push รอบ 22)
    # คืน (บรรทัดข้อความ, event ID ของรายการที่แสดงจริงทั้งหัวข้อ "วันนี้ต้องทำ" และ
    # "พรุ่งนี้ต้องเตรียม" — สำหรับบันทึก state รอบ 22/23 ตัวเตือนใช้ข้ามเตือนซ้ำทั้งสองแบบ)
    # รอบ 27 ข้อ 5 (นายเคาะ 22 พ.ย. 2569 หลังเทียบบอทสองตัวในเช้าวันเดียวกัน):
    # เรียงหัวข้อแบบทักทายของบอท Telegram ที่นายชอบ — เรื่องนัดขึ้นก่อน อากาศไว้ท้าย
    # และอากาศเฉพาะวันนี้ ไม่แนบบรรทัดย่อพยากรณ์พรุ่งนี้/มะรืนนี้ (ของเดิมรอบ 23
    # ข้อ 4(ก)) อีก เพราะนายบอกว่ารก อยากรู้ให้ถามอากาศเป็นช่วงเอาเองได้ ส่วน
    # fetch_city_forecast_brief ไม่มีการเรียกจากที่อื่นอยู่แล้ว — คงฟังก์ชันไว้เฉย ๆ
    # เผื่อวันหนึ่งอยากดึงบรรทัดย่อกลับมา จะได้ไม่ต้องเขียนใหม่
    header = "☀️ สวัสดีตอนเช้าครับทุกคน" if now.hour < 12 else "☀️ สวัสดีครับทุกคน"
    lines = [header]
    # รอบ 40: วันรำลึกถึงคุณแม่ (100 วัน / ครบรอบรายปี) แทรกบรรทัดเดียวหลังหัวทักทาย
    rem = remembrance_line(now)
    if rem:
        lines.append(rem)
    # รอบ 15: แนบสรุปกำหนดการวันนี้ — เดิมไม่มีรายการ = ไม่เติมหัวข้อเลย ทักทายจะได้สั้น
    # รอบ 27 ข้อ 3 (นายเคาะ 19 พ.ย. 2569): วันไม่มีนัดให้บอกชัด ๆ ว่า "วันนี้ไม่มี
    # นัดหมายครับ" แบบบอท Telegram แทนที่จะเงียบหายทั้งหัวข้อจนแยกไม่ออกว่าไม่มีนัด
    # หรือบอทดึงข้อมูลพัง — เงื่อนไขเหล็ก: บอกได้เฉพาะเมื่ออ่านปฏิทินสำเร็จจริง
    # (ธง ok จาก _today_schedule_entries) อ่านพลาดแล้วรายการว่างห้ามพูดว่าไม่มีนัด
    sched, listed_ids, sched_ok = _today_schedule_entries(now)
    if sched:
        lines.append("📌 วันนี้ต้องทำครับ")
        lines.extend(sched)
    elif sched_ok:
        lines.append("📌 วันนี้ต้องทำครับ")
        lines.append("วันนี้ไม่มีนัดหมายครับ")
    # รอบ 17: แนบหัวข้อ "พรุ่งนี้ต้องเตรียม" — ไม่มีเรื่องต้องเตรียม = ไม่เติมหัวข้อเลยเช่นกัน
    # รอบ 23 ข้อ 3: ID ของรายการหัวข้อนี้รวมเข้า listed_ids ด้วย — ตัวเตือนจะได้ข้าม
    # "เตือนล่วงหน้า 1 วัน" ของอีเวนต์ที่ทักทายเล่าไปแล้วในหัวข้อนี้ (เคสไฟล์ท SL507)
    prep, prep_ids = tomorrow_prep_entries(now)
    if prep:
        lines.append("🧺 พรุ่งนี้ต้องเตรียมครับ")
        lines.extend(prep)
        listed_ids = listed_ids + [i for i in prep_ids if i not in listed_ids]
    # รอบ 51: เคสจริงเช้า 27 ธ.ค. 2569 ทักเช้าใช้เวลา 27 วินาทีหลังข้อความแรก
    # อากาศสองเมืองเดิมดึงต่อกันทีละเมือง เปลี่ยนเป็นดึงพร้อมกันเพื่อคืนเวลาให้
    # reply token โดยคงลำดับเมืองเดิมในข้อความ
    try:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=max(1, len(WEATHER_CITIES))) as _ex:
            _weather = list(_ex.map(lambda c: fetch_city_weather(c[0], c[1], c[2]), WEATHER_CITIES))
    except Exception:
        _weather = [fetch_city_weather(name, lat, lon) for name, lat, lon in WEATHER_CITIES]
    for w in _weather:
        if w:
            lines.append(w)
    return lines, listed_ids

def send_greeting_push(now):
    # รอบ 22 (fallback ของทักทาย): เช้านี้ยังไม่มีใครทักในกลุ่มเลย แต่ถึงเวลาเตือนแรกของวันแล้ว —
    # ตัวเตือนเรียกฟังก์ชันนี้เพื่อ "อัปเกรด" push ครั้งนั้นให้เป็นทักทาย + list ทั้งวันแทนเตือนเดี่ยว
    # (ยังเป็น push ครั้งเดียว โควตาเท่าเดิม ไม่ได้เพิ่ม push ทักทายแยกตามหลักรอบ 17)
    # คืน list ของ event ID ที่ list ไป หรือ None ถ้าวันนี้ทักไปแล้ว/ส่งไม่สำเร็จ —
    # ผู้เรียก (ตัวเตือน) จะได้ส่งเตือนเดี่ยวของรายการนั้นตามปกติแทน: ทักทายไม่มา เตือนต้องไม่หาย
    group_id = FAMILY_GROUP_ID
    if not group_id:
        return None
    today = now.strftime('%Y-%m-%d')
    # รอบ 46: เช้านี้ reply token เคยหมดอายุเพราะเครื่องตื่นช้า (เคส 16 ธ.ค.
    # 2569 อาหนุ่ยทัก 09:30) และยังอยู่ในหน้าต่างเช้า — ห้าม push ทักทายแทน
    # ให้รอข้อความถัดไปในกลุ่มแล้ว reply ฟรี เลย 11:00 ค่อย push ตามกฎเดิม
    if (GREETING_PENDING.get('date') == today
            and GREETING_PENDING.get('group') == group_id and now.hour < 11):
        print(f"Morning greeting push deferred for {today}: waiting for next group message (reply token expired earlier)")
        return None
    lines, listed_ids = compose_greeting_lines(now)
    if not claim_greeting_state(group_id, today, listed_ids):
        return None
    try:
        line_bot_api.push_message(group_id, TextSendMessage(text="\n".join(lines)))
        print(f"Morning greeting sent via first-reminder push for {today}")
        return listed_ids
    except Exception as e:
        print(f"Greeting push failed: {e}")
        release_greeting_state(group_id)
        return None

def reminder_skippable_by_greeting(event, minutes, offsets):
    # รอบ 22: เตือนตัวนี้ข้ามได้เพราะอยู่ใน list เช้าแล้วใช่ไหม — ข้ามเฉพาะ "เตือนธรรมดาสุด":
    # เตือนครั้งเดียวก่อน 30 นาที (ค่าเริ่มต้นของระบบ) ของงานทั่วไปเท่านั้น
    # ยกเว้นเด็ดขาด: (1) เตือนหลายชั้นหรือเวลาเตือนอื่น = สมาชิกสั่งไว้ชัด/ระบบตั้งให้งานสำคัญ
    # (2) นัดหาหมอ/ใบนัด — เตือน 30 นาทีของงานกลุ่มนี้คือตัวกำหนดเวลาออกบ้าน พลาดแล้วมีต้นทุนจริง
    if minutes != 30 or list(offsets) != [30]:
        return False
    if is_hospital_appointment(event.get('summary', ''), event.get('description', '')):
        return False
    return True

def reminder_1day_skippable_by_greeting(event, minutes, offsets):
    # รอบ 23 ข้อ 3 — เตือนล่วงหน้า 1 วัน (ชั้น 1440 นาที) ข้ามได้ถ้าอีเวนต์อยู่ในหัวข้อ
    # "พรุ่งนี้ต้องเตรียม" ของทักทายเช้าวันนี้แล้ว (นายเคาะ 9 พ.ย. 2569)
    # เคสต้นเหตุ: ไฟล์ท SL507 (10 พ.ย. 10:30) ถูกทักทายเช้า 9 พ.ย. 09:31 list ในหัวข้อ
    # พรุ่งนี้ต้องเตรียมไปแล้ว แต่ 10:30 วันเดียวกัน push เตือนล่วงหน้า 1 วันยังยิงซ้ำเข้ากลุ่ม
    # เพราะกฎข้ามของรอบ 22 ครอบเฉพาะเตือน 30 นาที — ครอบครัวเห็นเรื่องเดิมสองรอบในชั่วโมงเดียว
    # หมายเหตุการตีความ 2 จุด: (1) ไม่บังคับ offsets == [1440] เหมือนกฎ 30 นาที เพราะเคสต้นเหตุ
    # คือไฟล์ทที่โฟลว์เที่ยวบินตั้งเตือน [1440, 180] ให้เองโดยสมาชิกไม่ได้สั่งชั้นไหนเป็นพิเศษ —
    # ข้ามเฉพาะ "ชั้น 1440 ที่กำลังจะยิง" ชั้นอื่น (เช่น 180 นาทีก่อนบิน) ยังยิงตามปกติ
    # (2) ยกเว้นนัดหาหมอ/ใบนัดเด็ดขาด: หัวใจของนัด รพ. คือเตือนล่วงหน้า 1 วันไว้เตรียมตัว/เอกสาร
    # (หลักรอบ 7) บรรทัดเตรียมในทักทายแทนที่ไม่ได้
    # (อัปเดตรอบ 29 ข้อ F: ข้อยกเว้นนี้ผ่อนลงเฉพาะนัด รพ. ที่ "ไม่มีการเตรียมตัวล่วงหน้า"
    # ผ่านฟังก์ชันคู่ reminder_1day_hospital_skippable_by_greeting — ฟังก์ชันนี้เองยัง
    # กันนัด รพ. ออกเหมือนเดิมทุกอย่าง)
    if minutes < 1440 or minutes % 1440 != 0:
        return False
    if is_hospital_appointment(event.get('summary', ''), event.get('description', '')):
        return False
    return True

def reminder_hospital_30_skippable_by_greeting(event, minutes, offsets):
    # รอบ 26 ข้อ 2 — ข้อยกเว้นเฉพาะ "ชั้น 30 นาที" ของนัด รพ. ที่ใช้แพตเทิร์นเตือนมาตรฐาน
    # [1440, 30] (แบบที่โฟลว์ใบนัด/ensure_hospital_reminders ตั้งให้เอง): ชั้นนี้ข้ามได้เมื่อ
    # นัดอยู่ใน list ทักทายเช้าวันนั้น (เงื่อนไขฝั่ง worker เช็ก greeted_today/listed_ids เอง)
    # เคสจริง 12 พ.ย. 2569: นัดเจาะเลือดของอากง 09:30 น. อาหนุ่ยพาออกบ้านตั้งแต่ ~07:00 น.
    # เจาะเลือดเสร็จ 07:27 น. ครอบครัวเดินทางกันแล้ว แต่เตือน 30 นาทียังยิงเข้ากลุ่มตอน 09:00 น.
    # ไม่มีผลอะไรเลยนอกจากรกกลุ่ม — ต่างจากเคสช่างอลูมิเนียมรอบ 22 ตรงที่รอบนั้นคืองานทั่วไป
    # ส่วนนัด รพ. ถูกกันออกจากการข้ามทั้งหมดตั้งแต่รอบ 22 เพราะกลัวพลาดเวลาออกบ้าน
    # นายเคาะแยกชั้นให้รอบนี้: ชั้น 1440 (เตรียมตัว/เอกสารล่วงหน้า 1 วัน) คือหัวใจของนัด รพ.
    # (สถานะรอบ 26: ห้ามข้ามเด็ดขาด — ถูกแทนที่บางส่วนในรอบ 29 ข้อ F: ข้ามได้เมื่อสรุปเช้า
    # เล่าไปแล้วและนัดนั้น "ไม่มีการเตรียมตัวล่วงหน้า" ดู reminder_1day_hospital_skippable_by_greeting)
    # ส่วนชั้น 30 นาทีของนัดที่ทักทายเช้าเล่าไปแล้วและบ้านออกเดินทางกันแล้ว ไม่มีอะไรให้พลาดอีก
    # เงื่อนไขกันพลาด 3 ชั้น: (1) ต้องเป็นชั้น 30 นาทีเท่านั้น (2) offsets ต้องเป็น [1440, 30]
    # มาตรฐานเป๊ะ ๆ — นัดที่สมาชิกสั่งเตือนหลายชั้นแบบกำหนดเอง (เช่น [1440, 180, 30]) ห้ามข้าม
    # เพราะสมาชิกตั้งใจสั่งเอง (3) ต้องเป็นนัด รพ. จริงตามตัวจำแนกชุดเดียวกับตัวเตือน
    # และฝั่ง worker ยังบังคับ greeted_today + event อยู่ใน listed_ids เหมือนกฎรอบ 22 —
    # วันไหนไม่มีทักทายเช้า ชั้น 30 นาทีนี้ยังยิงตามปกติเป็นตาข่ายสำรอง ไม่หายเงียบ
    if minutes != 30:
        return False
    if sorted(int(o) for o in offsets) != [30, 1440]:
        return False
    return is_hospital_appointment(event.get('summary', ''), event.get('description', ''))

# ===== รอบ 29 ข้อ F: ชั้น 1440 ของนัด รพ. ข้ามได้เมื่อสรุปเช้าเล่าไปแล้ว (ยกเว้นนัดมีเตรียมตัว) =====
# นายเคาะ 27 พ.ย. 2569 (10:35 น.) — แทนกฎเดิม "ชั้น 1440 ของนัด รพ. ไม่ข้ามเด็ดขาด"
# (รอบ 22/26) เหตุผล: โครงเตือนจริงของนัด รพ. 1 นัด = push 2 ครั้ง (1440 + 30 นาที)
# บวกโผล่ในสรุปเช้าอีก 2 ครั้ง (วันก่อนใน "พรุ่งนี้ต้องเตรียม" + วันนัดใน "วันนี้
# ต้องทำ") รวมเห็นเรื่องเดิม 4 รอบ ครอบครัวเริ่มรำคาญและโควตา push มีจำกัด กฎใหม่:
# ชั้นไหนที่สรุปเช้าเล่าไปแล้วให้ข้าม push ชั้นนั้น — ชั้น 30 นาทีทำแบบนี้อยู่แล้ว
# ตั้งแต่รอบ 26 ข้อ 2 รอบนี้ขยายชั้น 1440 ด้วยกลไกเดียวกันเป๊ะ ๆ (ต้องมีทักทายจริง
# + อีเวนต์อยู่ใน listed_ids ฝั่ง worker เป็นตัวคุม) วันไหนไม่มีใครทักเช้า push ยัง
# ยิงตามปกติเป็นตาข่ายสำรอง ไม่หายเงียบ
# ข้อยกเว้นตามเงื่อนไขของนาย: นัดที่มี "การเตรียมตัวล่วงหน้า" คง push 1440 ไว้เสมอ
# — เคสตั้งต้นคือนัด EEG 19 มี.ค. 2570 ของอานุก (ต้องสระผมล่วงหน้า 1 วัน ห้ามใส่
# น้ำมัน/ครีม/สเปรย์ และอดนอนคืนก่อนตรวจ) พลาดเรื่องแบบนี้คือนัดพังทั้งนัด ค่า push
# 1 อันถูกกว่ามาก ตัวจำแนกด้านล่างจึงจงใจเอียงไปทาง "ส่งไว้ก่อน": ไม่แน่ใจ = ส่ง

ADVANCE_PREP_KEYWORDS = ['เตรียมตัว', 'งดน้ำ', 'งดอาหาร', 'อดนอน', 'ล่วงหน้า']

def event_has_advance_prep(event):
    # นัดนี้มี "การเตรียมตัวล่วงหน้า" ไหม: (1) มีบล็อกขั้นตอนที่หัวข้อมีคำว่า เตรียมตัว
    # หรือ (2) description มีคำเตรียมตัว/งดน้ำ/งดอาหาร/อดนอน/ล่วงหน้า — เอียงไปทาง
    # "มี" เสมอเมื่อลังเล เพราะผลเสียของการข้ามเตือนนัดที่ต้องเตรียมตัว (EEG อดนอน/
    # สระผม) หนักกว่าข้อความ push เกิน 1 อันมาก
    desc = event.get('description', '') or ''
    for line in desc.split('\n'):
        s = line.strip()
        if s.endswith(':') and 'ขั้นตอน' in s and 'เตรียมตัว' in s:
            return True
    return any(k in desc for k in ADVANCE_PREP_KEYWORDS)

def reminder_1day_hospital_skippable_by_greeting(event, minutes, offsets):
    # คู่ของ reminder_hospital_30_skippable_by_greeting แต่สำหรับชั้น 1440 (รอบ 29 ข้อ F):
    # ข้ามได้เมื่อ (1) เป็นชั้น 1440 (2) เตือนเป็นแพตเทิร์นมาตรฐาน [1440, 30] ที่ระบบ
    # ตั้งให้เอง — นัดที่สมาชิกสั่งเตือนหลายชั้นเองห้ามแตะ (3) เป็นนัด รพ. จริงตามตัว
    # จำแนกชุดเดียวกับตัวเตือน (4) นัดนั้น "ไม่มี" การเตรียมตัวล่วงหน้า
    # ส่วนเงื่อนไขมีทักทายจริง + อีเวนต์อยู่ใน listed_ids ของหัวข้อ "พรุ่งนี้ต้องเตรียม"
    # ฝั่ง worker เช็กให้เหมือนกฎข้ามทุกตัวของไฟล์นี้
    if minutes != 1440:
        return False
    if sorted(int(o) for o in offsets) != [30, 1440]:
        return False
    if not is_hospital_appointment(event.get('summary', ''), event.get('description', '')):
        return False
    return not event_has_advance_prep(event)

def _is_invalid_reply_token_error(e):
    # รอบ 46: แยก error reply token หมดอายุ/ใช้ไม่ได้ ออกจาก error อื่น —
    # เคสเครื่อง Render ตื่นช้าเช้า 16 ธ.ค. 2569 LINE ตอบ 400 Invalid reply token
    return 'invalid reply token' in str(e).lower()


def early_morning_greeting(event, text=None):
    # รอบ 51: เคสจริง 25 และ 27 ธ.ค. 2569 ข้อความแรกของเช้าต้องผ่าน QA/
    # วิเคราะห์/บันทึกก่อนถึงตัวทักเช้าที่อยู่ท้ายโฟลว์ ประกอบเครื่อง Render
    # ตื่นช้า ทักเช้าจึงช้า 27 วินาทีหรือ reply token หมดอายุ ข้อความคุยทั่วไป
    # และสติกเกอร์ให้ทักก่อนงานอื่น ส่วนคำถาม/คำสั่ง/ประกาศนัดยังใช้โฟลว์เดิม
    # เพราะต้องใช้ reply token ตอบเรื่องนั้นก่อน
    try:
        group_id = getattr(event.source, 'group_id', None)
        if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
            return False
        now = datetime.now(pytz.timezone('Asia/Bangkok'))
        if not (5 <= now.hour < 11):
            return False
        if text:
            t = text.strip()
            blockers = ('?', 'ไหม', 'นัด', 'ตาราง', 'พรุ่งนี้', 'มะรืน', 'วันที่', 'ล้อหมุน',
                        'ยกเลิก', 'ตกลง', 'ส่วนตัว', 'กลุ่ม', 'ไม่เอา', 'ฟุตบอล', 'บอล',
                        'ผลบอล', 'โปรแกรมบอล', 'อันดับตาราง', 'ตารางคะแนน')
            if any(b in t for b in blockers):
                return False
        maybe_morning_greeting(event)
        return True
    except Exception as e:
        print(f"Early morning greeting error: {e}")
        return False

def maybe_morning_greeting(event):
    # เรียกจากจุดที่แน่ใจว่าบอทยังไม่ได้ใช้ reply token ของข้อความนั้นเท่านั้น (ทุกโฟลว์ที่ตอบแล้วจะ return/ข้ามไปก่อน)
    # (เดิมสถานะจำในหน่วยความจำอย่างเดียวและยอมรับว่าถ้าเครื่องรีสตาร์ตกลางเช้าอาจทักซ้ำ — รอบ 20
    # ยกเลิกข้อยอมรับนั้นแล้ว เพราะเกิดจริงเมื่อ 6 พ.ย. 2569 จากการ deploy กลางเช้า ดูคอมเมนต์รอบ 20
    # ที่ read_persisted_greeting ด้านบน: ตอนนี้เช็ก/จองสิทธิ์ใน Google Sheet ควบคู่กับหน่วยความจำ)
    # รอบ 18 — เคสจริง 5 พ.ย. 2569 (บั๊กทักทายซ้ำ 2 รอบ): แม่หน่อยส่งข้อความเช้าติดกัน 2 อัน
    # ห่างกัน 2 วินาที (09:12:54 และ 09:12:56) log ขึ้น "Morning greeting sent" สองครั้งใน
    # วินาทีเดียวกัน (09:13:12) — ต้นเหตุคือโค้ดเดิมตั้งธง MORNING_GREETED "หลัง" ดึงข้อมูล
    # อากาศ+ตารางเสร็จ (งานที่กินเวลาหลายวินาที) ระหว่างนั้นข้อความที่สองซึ่งประมวลผลพร้อมกัน
    # อีกเส้นเข้ามาเช็กธงก็ยังเห็นเป็นค่าว่าง เลยผ่านด่านทั้งคู่ หลักแก้: "จองสิทธิ์ก่อนทำงาน"
    # คือล็อกแล้วตั้งธงทันทีตั้งแต่ต้นฟังก์ชัน ใครมาทีหลังเห็นธงแล้วถอยเลย ส่วนงานดึงอากาศ
    # ทำนอกล็อกตามปกติ (ไม่ต้องให้ใครรอ) — ถ้าสร้างข้อความหรือส่งไม่สำเร็จจริง ๆ ค่อยคืนสิทธิ์
    # ใน except ให้ข้อความถัดไปของเช้านั้นลองทักใหม่ได้ ไม่ใช่เสียสิทธิ์ทักไปทั้งวัน
    claimed = False
    persisted_claim = False
    today = None
    group_id = None
    try:
        group_id = getattr(event.source, 'group_id', None)
        if not group_id or (FAMILY_GROUP_ID and group_id != FAMILY_GROUP_ID):
            return
        now = datetime.now(pytz.timezone('Asia/Bangkok'))
        if not (5 <= now.hour < 11):
            return
        today = now.strftime('%Y-%m-%d')
        with MORNING_GREETING_LOCK:
            if MORNING_GREETED['date'] == today and MORNING_GREETED['group'] == group_id:
                return
            # รอบ 20: เช็กธงถาวรใน Google Sheet ก่อนจองสิทธิ์ — ถ้าวันนี้ทักไปแล้ว (เช่น โปรเซสก่อน
            # หน้าโดน deploy ทับ) ให้จำลงหน่วยความจำแล้วถอยเลย ไม่ทักซ้ำ การอ่าน/เขียนชีตอยู่ในล็อก
            # เพราะเป็นส่วนหนึ่งของการจองสิทธิ์ (ยอมให้ข้อความแรกของวันรอนิดหน่อย ดีกว่าปล่อยสองเส้น
            # แข่งกันอ่านค่าว่างพร้อมกันแบบบั๊กเดิม) ส่วนงานดึงอากาศยังทำนอกล็อกเหมือนเดิม
            state_ok, persisted_date = read_persisted_greeting(group_id)
            if state_ok and persisted_date == today:
                MORNING_GREETED['date'] = today
                MORNING_GREETED['group'] = group_id
                return
            MORNING_GREETED['date'] = today
            MORNING_GREETED['group'] = group_id
            claimed = True
            if state_ok:
                persisted_claim = write_persisted_greeting(group_id, today)
        lines, listed_ids = compose_greeting_lines(now)
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text="\n".join(lines)))
        # รอบ 22: บันทึก ID รายการที่เพิ่ง list ไปลง state — ตัวเตือนจะข้ามเตือน 30 นาที
        # ของรายการเหล่านั้น (เฉพาะเตือนธรรมดาของงานทั่วไป ดู reminder_skippable_by_greeting)
        write_greeting_listed(group_id, today, listed_ids)
        GREETING_PENDING['date'] = None
        GREETING_PENDING['group'] = None
        print(f"Morning greeting sent for {today}")
    except Exception as e:
        print(f"Morning greeting error: {e}")
        if claimed and _is_invalid_reply_token_error(e):
            # รอบ 46: token หมดอายุเพราะเครื่องตื่นช้า/ประกอบข้อความนาน —
            # ไม่ push แทนให้เปลืองโควตา ตั้งธงรอข้อความถัดไปในกลุ่มช่วงเช้า
            # แล้ว reply ฟรี (สิทธิ์ที่จองถูกคืนด้านล่าง ข้อความถัดไปจึงทักได้)
            GREETING_PENDING['date'] = today
            GREETING_PENDING['group'] = group_id
            print(f"Morning greeting pending for {today}: reply token expired, waiting for next group message")
        if claimed:
            # คืนสิทธิ์ที่จองไว้ เพราะรอบนี้ส่งไม่สำเร็จ — ข้อความถัดไปในเช้าเดียวกันจะได้ลองใหม่
            with MORNING_GREETING_LOCK:
                if MORNING_GREETED['date'] == today and MORNING_GREETED['group'] == group_id:
                    MORNING_GREETED['date'] = None
                    MORNING_GREETED['group'] = None
            # รอบ 20: คืนสิทธิ์ฝั่งชีตด้วย (เฉพาะกรณีที่รอบนี้เป็นคนเขียนจองเอง) ไม่งั้นธงถาวร
            # จะค้างเป็นวันนี้ทั้งที่ยังไม่ได้ทักจริง แล้วไม่มีข้อความไหนทักได้อีกเลยทั้งวัน
            if persisted_claim:
                write_persisted_greeting(group_id, '')

# ===== รอบ 13: เมนูฟุตบอลไทยลีก 1 แบบ Flex ให้อากง =====
# ที่มา: อากงชอบดูบอลมาก เชียร์ 2 ทีมคือ อยุธยา ยูไนเต็ด กับ ลำพูน วอริเออร์ — นายออกแบบเอง (31 ต.ค. 2569):
# พิมพ์ "ฟุตบอล" → บอทส่งการ์ด Flex มี 4 ปุ่ม (โปรแกรมแข่ง / ผลการแข่ง / ทีมลำพูน / ทีมอยุธยา) กดปุ่มแล้วบอทตอบเป็นข้อความ
# ปุ่มใช้สัญญาณ postback (ไม่ใช่ข้อความ) เลยต้องมีตัวรับ PostbackEvent แยกต่างหากอยู่ด้านล่างไฟล์
# แหล่งข้อมูล: FotMob (ลีก id 8984) ดึงครั้งเดียวได้ครบทั้งฤดูกาล 240 นัด พร้อมสกอร์จริง
# (รอบ 39: เดิมยิง API หลังบ้านตรง ๆ ไม่ต้องใช้ key — แต่ 2 ธ.ค. 2569 FotMob เอา API ไปอยู่หลัง
# ลายเซ็น x-mas ตอบ 401 หมด บอทเลยดึงไม่ได้ตั้งแต่ตอนนั้น (อากงเจอ 4 ธ.ค.) รอบนี้เปลี่ยนมาอ่าน
# JSON ชุดเดียวกันที่ฝังมากับหน้าเว็บสาธารณะแทน ดู fetch_football_matches; ส่วน TheSportsDB/
# SofaScore/ESPN ใช้ไม่ได้ด้วยเหตุผลของแต่ละเจ้า — รายละเอียดอยู่ในคอมเมนต์ของรอบ 39 ที่จุดดึง)
# ชั้นความระวังแบบเดียวกับอากาศ: แคช 15 นาที (กันยิงถี่+กันโดนจำกัด) และถ้าดึงไม่ได้ให้ตอบสุภาพ ไม่ทำให้โฟลว์อื่นพัง
# ขอบเขตฉบับแรกตามที่นายสั่ง "เอาแค่นี้ก่อน": ปุ่มลีก = โปรแกรม/ผล "รอบสัปดาห์นี้" (หน้าต่าง 7 วัน หลุดหน้าต่างใช้รอบแข่งแทน)
# ส่วนปุ่มทีม = ผลล่าสุด 3 นัด + โปรแกรมถัดไป 3 นัดของทีมนั้น — รออากงใช้จริงแล้วค่อยปรับตามที่เขาอยากได้
FOOTBALL_LEAGUE_ID = 8984
FOOTBALL_CACHE = {'ts': None, 'matches': [], 'table': []}
THAI_TEAM_NAMES = {
    'Ayutthaya United FC': 'อยุธยา ยูไนเต็ด',
    'Lamphun Warrior': 'ลำพูน วอริเออร์',
    'BG Pathum United': 'บีจี ปทุม ยูไนเต็ด',
    'Bangkok United': 'ทรู แบงค็อก ยูไนเต็ด',
    'Buriram United': 'บุรีรัมย์ ยูไนเต็ด',
    'Chiangrai United': 'เชียงราย ยูไนเต็ด',
    'Chonburi FC': 'ชลบุรี เอฟซี',
    'Pattani FC': 'ปัตตานี เอฟซี',
    'Port FC': 'การท่าเรือ เอฟซี',
    'Thai Port FC': 'การท่าเรือ เอฟซี',
    'Port MTI FC': 'การท่าเรือ เอฟซี',
    'Prachuap FC': 'พีที ประจวบ เอฟซี',
    'PT Prachuap FC': 'พีที ประจวบ เอฟซี',
    'Rasisalai United': 'ราษีไศล ยูไนเต็ด',
    'Ratchaburi FC': 'ราชบุรี เอฟซี',
    'Rayong FC': 'ระยอง เอฟซี',
    'Sisaket United': 'ศรีสะเกษ ยูไนเต็ด',
    'Sukhothai FC': 'สุโขทัย เอฟซี',
    'Uthai Thani FC': 'อุทัยธานี ฟอเรสท์',
    'Uthai Thani Forest': 'อุทัยธานี ฟอเรสท์',
}
FOOTBALL_TEAMS = {
    'lamphun': ('ลำพูน วอริเออร์', 'Lamphun'),
    'ayutthaya': ('อยุธยา ยูไนเต็ด', 'Ayutthaya'),
}
THAI_WEEKDAYS_SHORT = ['จ', 'อ', 'พ', 'พฤ', 'ศ', 'ส', 'อา']
THAI_MONTHS_SHORT = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.']

def thai_team_name(en_name):
    return THAI_TEAM_NAMES.get(en_name, en_name)

def fetch_football_matches():
    # คืน list ของนัดทั้งฤดูกาลในรูป dict เรียบง่าย; แคช 15 นาที; ดึงไม่ได้และไม่มีแคชคืน []
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    if FOOTBALL_CACHE['ts'] and (now - FOOTBALL_CACHE['ts']) < timedelta(minutes=15) and FOOTBALL_CACHE['matches']:
        return FOOTBALL_CACHE['matches']
    try:
        # รอบ 39 (เคสจริง 4 ธ.ค. 2569 18:08 น.: อากงกดเมนูบอล 3 ครั้ง บอทตอบดึงข้อมูลไม่ได้ทุกครั้ง):
        # FotMob เอา API หลังบ้านไปอยู่หลังลายเซ็น x-mas ตั้งแต่ 2 ธ.ค. 2569 — endpoint เดิมตอบ 401
        # เราไม่ปลอมลายเซ็น (มันคือมาตรการกันบอทของเขา) แต่หน้าเว็บสาธารณะของ FotMob เองเป็น
        # server-rendered และฝัง JSON ชุดเดียวกันไว้ในแท็ก __NEXT_DATA__ (props.pageProps มี
        # fixtures.allMatches + table โครงเดิมเป๊ะ) อ่านจากตรงนั้นแทน — ตรวจสด 4 ธ.ค. เย็นแล้ว:
        # 240 นัดครบฤดูกาล ตาราง 16 แถว สกอร์จริงตรง โค้ดถัดจากจุดนี้เลยไม่ต้องแก้สักบรรทัด
        # หมายเหตุ: หน้าเว็บหนัก ~880 KB (API เดิม ~300 KB) แต่เราดึงเมื่อมีคนถาม + แคช 15 นาทีอยู่แล้ว
        url = f"https://www.fotmob.com/leagues/{FOOTBALL_LEAGUE_ID}/fixtures?season=2026%2F2027"
        req = urllib.request.Request(url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/json;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.9',
        })
        with urllib.request.urlopen(req, timeout=15) as resp:
            page_html = resp.read().decode('utf-8')
        next_data_match = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page_html, re.S)
        if not next_data_match:
            raise ValueError('FotMob fixtures page has no __NEXT_DATA__ (layout changed?)')
        data = (json.loads(next_data_match.group(1)).get('props') or {}).get('pageProps') or {}
        if not data:
            raise ValueError('FotMob fixtures page has empty pageProps')
        raw = ((data.get('fixtures') or {}).get('allMatches')) or []
        tz = pytz.timezone('Asia/Bangkok')
        matches = []
        for m in raw:
            status = m.get('status') or {}
            utc = status.get('utcTime')
            if not utc:
                continue
            try:
                start = datetime.fromisoformat(utc.replace('Z', '+00:00')).astimezone(tz)
            except ValueError:
                continue
            matches.append({
                'round': int(m.get('round') or 0),
                'home': (m.get('home') or {}).get('name', ''),
                'away': (m.get('away') or {}).get('name', ''),
                'start': start,
                'finished': bool(status.get('finished')),
                'score': status.get('scoreStr') or '',
            })
        matches.sort(key=lambda x: x['start'])
        # รอบ 16: ตารางคะแนนอยู่ใน payload เดียวกันนี้อยู่แล้ว (data['table']) ไม่ต้องยิง API เพิ่ม —
        # แยก try ของตัวเองไว้ ถ้าฟอร์แมตตารางเปลี่ยน แมตช์ยังทำงานต่อได้ตามเดิม
        try:
            groups = data.get('table') or []
            rows = []
            if groups:
                all_rows = (((groups[0].get('data') or {}).get('table') or {}).get('all')) or []
                for r in all_rows:
                    rows.append({
                        'pos': int(r.get('idx') or 0),
                        'name': r.get('name', ''),
                        'played': int(r.get('played') or 0),
                        'wins': int(r.get('wins') or 0),
                        'draws': int(r.get('draws') or 0),
                        'losses': int(r.get('losses') or 0),
                        'scores': r.get('scoresStr') or '',
                        'gd': int(r.get('goalConDiff') or 0),
                        'pts': int(r.get('pts') or 0),
                    })
                rows.sort(key=lambda x: x['pos'])
            if rows:
                FOOTBALL_CACHE['table'] = rows
        except Exception as e:
            print(f"Football table parse failed: {e}")
        if matches:
            FOOTBALL_CACHE['ts'] = now
            FOOTBALL_CACHE['matches'] = matches
        return matches
    except Exception as e:
        print(f"Football fetch failed: {e}")
        return FOOTBALL_CACHE['matches']

def fmt_match_time(dt):
    return f"{THAI_WEEKDAYS_SHORT[dt.weekday()]} {dt.day} {THAI_MONTHS_SHORT[dt.month - 1]} {dt.strftime('%H:%M')}"

def fmt_fixture_line(m):
    return f"• {fmt_match_time(m['start'])} น. {thai_team_name(m['home'])} vs {thai_team_name(m['away'])}"

def fmt_result_line(m):
    score = m['score'].replace('-', '–').replace(' ', '')
    return f"• {thai_team_name(m['home'])} {score} {thai_team_name(m['away'])} ({fmt_match_time(m['start'])})"

def football_fixtures_text():
    # ปุ่ม "โปรแกรมแข่ง": คู่ที่ยังไม่แข่งภายใน 7 วันข้างหน้า (ทุกทีม) — ถ้าหน้าต่างว่าง (ช่วงพักลีก)
    # ให้ใช้ "รอบแข่งถัดไป" ทั้งรอบแทน จะได้ไม่ตอบว่าไม่มีโปรแกรมทั้งที่ยังมีแข่ง
    matches = fetch_football_matches()
    if not matches:
        return "ตอนนี้ดึงข้อมูลฟุตบอลไม่ได้ ลองอีกครั้งนะครับ 🙏"
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    upcoming = [m for m in matches if not m['finished'] and m['start'] >= now - timedelta(hours=3)]
    week = [m for m in upcoming if m['start'] <= now + timedelta(days=7)]
    if week:
        chosen, header = week, "⚽ โปรแกรมแข่งไทยลีก 1 สัปดาห์นี้"
    elif upcoming:
        next_round = upcoming[0]['round']
        chosen = [m for m in upcoming if m['round'] == next_round]
        header = f"⚽ โปรแกรมแข่งไทยลีก 1 นัดที่ {next_round}"
    else:
        return "ฤดูกาลนี้แข่งครบทุกนัดแล้วครับ 🏆"
    lines = [header] + [fmt_fixture_line(m) for m in chosen]
    return "\n".join(lines)

def football_results_text():
    # ปุ่ม "ผลการแข่ง": ผลที่จบแล้วภายใน 7 วันที่ผ่านมา — ถ้าไม่มี (ช่วงพัก) ใช้รอบล่าสุดที่มีผลแทน
    matches = fetch_football_matches()
    if not matches:
        return "ตอนนี้ดึงข้อมูลฟุตบอลไม่ได้ ลองอีกครั้งนะครับ 🙏"
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    finished = [m for m in matches if m['finished']]
    if not finished:
        return "ยังไม่มีผลการแข่งขันในฤดูกาลนี้ครับ"
    week = [m for m in finished if m['start'] >= now - timedelta(days=7)]
    if week:
        chosen, header = week, "🏁 ผลการแข่งไทยลีก 1 สัปดาห์นี้"
    else:
        last_round = finished[-1]['round']
        chosen = [m for m in finished if m['round'] == last_round]
        header = f"🏁 ผลการแข่งไทยลีก 1 นัดที่ {last_round}"
    lines = [header] + [fmt_result_line(m) for m in chosen]
    return "\n".join(lines)

def football_team_text(team_key):
    # ปุ่มทีม (ลำพูน/อยุธยา): ผลล่าสุด 3 นัด + โปรแกรมถัดไป 3 นัดของทีมนั้น
    label, needle = FOOTBALL_TEAMS[team_key]
    matches = fetch_football_matches()
    if not matches:
        return "ตอนนี้ดึงข้อมูลฟุตบอลไม่ได้ ลองอีกครั้งนะครับ 🙏"
    mine = [m for m in matches if needle in m['home'] or needle in m['away']]
    past = [m for m in mine if m['finished']][-3:]
    nxt = [m for m in mine if not m['finished']][:3]
    lines = [f"⚽ {label}"]
    if past:
        lines.append("ผลล่าสุด:")
        lines += [fmt_result_line(m) for m in past]
    if nxt:
        lines.append("โปรแกรมถัดไป:")
        lines += [fmt_fixture_line(m) for m in nxt]
    if not past and not nxt:
        lines.append("ยังไม่มีข้อมูลของทีมนี้ในฤดูกาลนี้ครับ")
    return "\n".join(lines)

def fetch_football_table():
    # ตารางคะแนนล่าสุด — ตัวดึงแมตช์ด้านบนพ่วงตารางจาก payload เดียวกันมาใส่แคชไว้แล้ว
    # เรียก fetch_football_matches() ก่อนเสมอเพื่อกระตุ้น/ใช้แคชชุดเดียวกัน (แคช 15 นาที)
    fetch_football_matches()
    return FOOTBALL_CACHE.get('table') or []

def football_table_text():
    # ปุ่ม "อันดับตาราง" (รอบ 16 — นายขอเพิ่ม 2 พ.ย. 2569 เอาใจอากง หลังเมื่อวาน (1 พ.ย.) ทีมที่อากงเชียร์
    # ชนะทั้งคู่: อยุธยาบุกชนะสุโขทัย 0–3, ลำพูนบุกชนะระยอง 0–4 อันดับของสองทีมขยับขึ้นชัดเจน —
    # อยุธยาขึ้นที่ 3 (13 แต้ม), ลำพูนที่ 8 (10 แต้ม) จากข้อมูล FotMob ณ เช้า 2 พ.ย.)
    # รูปแบบบรรทัด: อันดับ + ชื่อทีมไทย + แต้มเป็นตัวหลัก อ่านง่ายบนมือถือ ส่วนแข่ง/ชนะ-เสมอ-แพ้/ประตู
    # ใส่ย่อไว้ท้ายบรรทัดเดียวกัน; สองทีมของอากงติดสัญลักษณ์เดียวกับปุ่มทีมในการ์ด (⚔️/🐂) ให้กวาดตาเจอไว
    rows = fetch_football_table()
    if not rows:
        return "ตอนนี้ดึงอันดับตารางไม่ได้ ลองอีกครั้งนะครับ 🙏"
    lines = ["📊 อันดับตารางไทยลีก 1 (ล่าสุด)"]
    for r in rows:
        mark = ''
        if 'Ayutthaya' in r['name']:
            mark = ' ⚔️'
        elif 'Lamphun' in r['name']:
            mark = ' 🐂'
        lines.append(
            f"{r['pos']}. {thai_team_name(r['name'])}{mark} — {r['pts']} แต้ม "
            f"(แข่ง {r['played']}, ช{r['wins']} ส{r['draws']} พ{r['losses']}, ประตู {r['scores']}, ผลต่าง {r['gd']:+d})"
        )
    return "\n".join(lines)

def build_football_menu_flex():
    # การ์ด Flex ปุ่มตามที่นายออกแบบ (รอบ 13 = 4 ปุ่ม, รอบ 16 เพิ่มปุ่มที่ 5 "อันดับตาราง") —
    # ปุ่มส่ง postback กลับมาที่ตัวรับ PostbackEvent
    # (ข้อความในการ์ดต้องมี alt_text เสมอ ไม่งั้น LINE ปฏิเสธข้อความ Flex ทั้งอัน)
    def menu_button(label, data, color):
        return ButtonComponent(
            action=PostbackAction(label=label, data=data, display_text=label),
            style='primary', color=color, height='sm',
        )
    body = BoxComponent(layout='vertical', spacing='md', contents=[
        TextComponent(text='⚽ ฟุตบอลไทยลีก 1', weight='bold', size='lg'),
        TextComponent(text='เลือกดูข้อมูลได้เลยครับ', size='sm', color='#666666'),
        SeparatorComponent(),
        menu_button('📅 โปรแกรมแข่ง', 'football:fixtures', '#1DB446'),
        menu_button('🏁 ผลการแข่ง', 'football:results', '#1DB446'),
        menu_button('📊 อันดับตาราง', 'football:table', '#1DB446'),
        menu_button('🐂 ทีมลำพูน วอริเออร์', 'football:lamphun', '#0B6E4F'),
        menu_button('⚔️ ทีมอยุธยา ยูไนเต็ด', 'football:ayutthaya', '#0B6E4F'),
    ])
    bubble = BubbleContainer(body=body)
    return FlexSendMessage(alt_text='เมนูฟุตบอลไทยลีก 1', contents=bubble)

@app.route("/", methods=['GET'])
def index():
    # หน้าเช็กสถานะ: เปิด URL หลักในเบราว์เซอร์ หรือให้ UptimeRobot ping จะได้คำตอบ 200 OK
    return "Family Travel & Kitchen Bot is running!", 200

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

# ===== โหมดถาม-ตอบตารางนัด / วันพระ (เพิ่ม 21 ต.ค. 2569) =====
# ตอบคำถามเรื่องตารางจากปฏิทินครอบครัวจริง: วันพระตอบด้วยโค้ดล้วน ๆ (แม่น ไม่ใช้ AI)
# ส่วนคำถามนัดทั่วไป ส่งรายการนัดให้ Gemini ช่วยจับคู่ความหมาย (เช่น "ไป รพ." = "พบหมอ") แล้วเรียบเรียงคำตอบ
THAI_WEEKDAYS = ['วันจันทร์', 'วันอังคาร', 'วันพุธ', 'วันพฤหัสบดี', 'วันศุกร์', 'วันเสาร์', 'วันอาทิตย์']
THAI_MONTHS = ['', 'มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน',
               'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม']
QA_CREATE_VERBS = ['ตั้งเตือน', 'ตั้งนัด', 'จองนัด', 'เพิ่มนัด', 'บันทึกนัด', 'ตั้งนัดหมาย', 'จองนัดหมาย', 'เพิ่มนัดหมาย', 'บันทึกนัดหมาย']
# หมายเหตุ: ห้ามใส่คำเปล่า ๆ อย่าง 'นัดหมาย' ในลิสต์นี้ — เคสจริง 23 ต.ค. 2026: คำถามในกลุ่ม "วันนี้มีนัดหมายอะไรไหม"
# โดนกันเป็นคำสั่งสร้างนัดเพราะมีคำว่า นัดหมาย ทั้งที่มีคำถาม 'ไหม' ชัด ๆ (ส่วนคำสั่งสร้างนัดที่ไม่มีคำถาม cue
# จะไหลไปโหมดสร้างนัดเองอยู่แล้ว เพราะ is_schedule_question บังคับว่าต้องมี question cue ถึงจะตอบ)
# สัญญาณคำถามแบบเข้ม (แก้ 21 ต.ค. 20:20): คิวอ่อน ๆ อย่าง "เหลือ/บ้าง/เดือนนี้" เคยทำให้ข้อความประกาศธรรมดาโดนตีเป็นคำถาม บอทเลยตอบซ้ำทั้งที่ไม่มีใครถาม
QA_QUESTION_CUES = ['ไหม', 'มั้ย', 'เมื่อไหร่', 'เมื่อไร', 'วันไหน', 'อะไรบ้าง', 'หรือเปล่า', 'กี่โมง', 'กี่วัน', 'เท่าไหร่', 'รู้ไหม']

# รอบ 29 ข้อ A (เคสจริง 27 พ.ย. 2569 — นัดตัดไหมของอานุกหายจากปฏิทิน): คำใบ้ 'ไหม' แบบ
# substring จับคำว่า "ตัด**ไหม**" ในข้อความตอบของนาย ("นัดตัดไหม เลื่อนเป็นเสาร์ที่ 28
# พฤศจิกายน 2569 เวลา 10:00") เป็นคำถามตารางนัดเฉยเลย ทั้งที่มันคือ "คำตอบเวลา" ของ
# โฟลว์ใบนัดที่บอทถามค้างไว้ — QA แย่งตอบก่อน (แถมคำตอบ QA สะท้อนคำพูดของนายกลับผ่าน
# Gemini จนฟังเหมือนนัดมีอยู่จริง) แล้วโฟลว์คำตอบค้างทั้งหมดถูกข้าม นัดเลยไม่ถูกบันทึก
# กฎใหม่: 'ไหม'/'รู้ไหม' นับเป็นคำใบ้คำถามเฉพาะเมื่ออยู่ "ท้ายข้อความ" เท่านั้น
# (ยอมคำลงท้าย ครับ/คะ/นะ/เหรอ และเครื่องหมาย ? ต่อท้ายได้) — คำถามจริงของบ้านนี้
# ลงท้ายด้วยไหมเสมอ ส่วนไหมที่อยู่กลางคำ/กลางประโยค (ตัดไหม, ไหมพรม, ...) ไม่ใช่คำถาม
def qa_cue_matches(text, cue):
    if cue in ('ไหม', 'รู้ไหม'):
        return re.search(r'ไหม\s*(ครับ|คะ|ค่ะ|นะครับ|นะคะ|เหรอ|หรอ)?\s*[?？]?\s*$',
                         (text or '').strip()) is not None
    return cue in (text or '')
# ข้อความประกาศ/ชวนสมาชิกส่งข้อมูล ไม่ใช่คำถามถึงบอท — ห้ามแย่งตอบ
QA_ANNOUNCE_CUES = ['แจ้งได้', 'แจ้งมา', 'แจ้งเข้ามา', 'ส่งมา', 'บอกมา', 'รวบรวม', 'ฝากแจ้ง']

def is_schedule_question(text):
    t = text.strip()
    # มีคำสั่งสร้างนัดชัด ๆ → ไม่แย่ง ให้ไหลไปโหมดสร้างนัดตามเดิม
    if any(v in t for v in QA_CREATE_VERBS):
        return False
    # คำสั่งถอดใบนัดจากรูป (ขั้น 0.85) มีโฟลว์ของตัวเอง → ไม่แย่ง (เคสเทสต์สด 31 ต.ค.: "ช่วยทำนัดหมายจากรูปได้ไหม"
    # มีคำว่า นัด+ได้ไหม เลยโดน QA ตอบเป็นรายการนัดทั้งสัปดาห์แทนที่จะไปถอดรูป)
    if any(tr in t for tr in APPT_TRIGGERS):
        return False
    # ข้อความประกาศให้สมาชิกส่งข้อมูล ไม่ใช่คำถามถึงบอท
    if any(c in t for c in QA_ANNOUNCE_CUES):
        return False
    if 'ลอยกระทง' in t and any(qa_cue_matches(t, c) for c in QA_QUESTION_CUES + ['ถัดไป', 'ครั้งหน้า', 'รอบหน้า']):
        return True
    # คำถามวันหยุด (คริสต์มาส/ปีใหม่/สงกรานต์...) — แหล่งข้อมูลคือปฏิทิน
    # วันหยุดของ Google ไม่ใช่ปฏิทินครอบครัว ดู answer_holiday
    if match_holiday_keyword(t) and any(qa_cue_matches(t, c) for c in QA_QUESTION_CUES + ['ถัดไป', 'ครั้งหน้า', 'รอบหน้า']):
        return True
    # ถามวันหยุดแบบสั้น ๆ ไม่มีคำถามปิดท้าย ("แล้ววันสงกรานต์หละ") ก็ถือเป็นคำถาม
    if is_bare_holiday_ask(t):
        return True
    if 'วันพระ' in t and any(qa_cue_matches(t, c) for c in QA_QUESTION_CUES + ['ถัดไป', 'ครั้งหน้า', 'รอบหน้า']):
        return True
    if ('นัด' in t or 'ตาราง' in t or 'กำหนดการ' in t or 'แผน' in t) and any(qa_cue_matches(t, c) for c in QA_QUESTION_CUES):
        return True
    # คำขอตารางแบบไม่มีคำถาม cue ก็คือคำถามถึงบอท (เคสจริง 23 ต.ค. 2026: อาหนุ่ยพิมพ์
    # "ตารางงานพรุ่งนี้หน่อย" — ไม่มี ไหม/เมื่อไหร่/อะไรบ้าง บอทเลยเงียบ ไม่ตอบอะไรเลย)
    if ('ตาราง' in t or 'กำหนดการ' in t) and any(d in t for d in ['วันนี้', 'พรุ่งนี้', 'มะรืน', 'สัปดาห์', 'อาทิตย์', 'เดือน']):
        return True
    return False

def is_image_summary_request(text):
    # ขอให้สรุป/อ่าน "รูป" — บอทยังสรุปเนื้อหาจากรูปในแชตไม่ได้ (รูปถูกบันทึกเข้าชีตอย่างเดียว)
    # เคสจริง 23 ต.ค. 2026: "สรุปตารางงานจากรูปที่ส่งนี้ได้ไหม" มีคำว่า ตาราง+ไหม เลยโดน QA ปฏิทิน
    # แย่งไปตอบจากปฏิทินครอบครัวแทน ทั้งที่คนถามหมายถึงรูปตารางสอบที่เพิ่งส่ง — ต้องกันไว้ก่อนถึง QA
    # ยกเว้นงานถอดรูปเที่ยวบิน (ขั้น 0.8) ที่มีทริกเกอร์และโฟลว์ของตัวเอง
    t = text.strip()
    if any(w in t for w in ['เที่ยวบิน', 'ตั๋ว', 'ไฟลต์']):
        return False
    if any(w in t for w in ['ใบนัด', 'นัดจากรูป', 'นัดหมายจากรูป']):
        return False  # งานถอดรูปใบนัด (ขั้น 0.85) มีโฟลว์ของตัวเองเหมือนเที่ยวบิน
    return ('สรุป' in t or 'อ่าน' in t) and any(w in t for w in ['รูป', 'ภาพ'])

def fmt_thai_date(dt):
    return f"{THAI_WEEKDAYS[dt.weekday()]}ที่ {dt.day} {THAI_MONTHS[dt.month]} {dt.year + 543}"

def fmt_thai_datetime(dt):
    return f"{fmt_thai_date(dt)} เวลา {dt.strftime('%H:%M')} น."

# ===== รอบ 31: ประตูปฏิทินส่วนตัวสำหรับถาม-ตอบตารางนัด =====
# เคสจริงเช้า 2 ธ.ค. 2569: นายเทสต์ถามบอทแบบ 1:1 ว่า "วันนี้มีนัดอะไรไหม" บอทตอบ
# ได้เฉพาะนัดในปฏิทินครอบครัว ส่วนนัดงาน/นัดส่วนตัวของนายอยู่ในปฏิทินส่วนตัวที่
# บอทไม่เคยเห็น นายจึงสั่งให้บอทดูปฏิทินของนายด้วย "กรณีเรามาถามส่วนตัวเรื่องนัด
# เรา" แต่ย้ำชัดว่ากลุ่มบ้านตั้งทองให้ตอบเฉพาะปฏิทินบ้านตั้งทอง — ประตูนี้จึงเข้ม
# สองชั้น: ต้องเป็นแชต 1:1 จริง (ไม่มี group_id และไม่มี room_id) และผู้ถามต้อง
# เป็น ADMIN_USER_ID (นาย) เท่านั้น สมาชิกคนอื่นถาม 1:1 หรือใครถามในกลุ่ม/ห้อง
# จะได้ขอบเขตปฏิทินครอบครัวอย่างเดียวเหมือนเดิมทุกประการ กันนัดส่วนตัวของนาย
# รั่วไปถึงคนอื่นผ่านบอท
def qa_include_personal(event):
    src = getattr(event, 'source', None)
    if src is None:
        return False
    if getattr(src, 'group_id', None) or getattr(src, 'room_id', None):
        return False
    return getattr(src, 'user_id', None) == ADMIN_USER_ID

def fetch_upcoming_events(days=30, max_results=100, include_personal=False):
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    service = get_calendar_service()
    # รอบ 31: ค่าเริ่มต้นค้นเฉพาะปฏิทินครอบครัวเหมือนเดิมทุกประการ — เฉพาะเมื่อ
    # include_personal=True (ซึ่งประตู qa_include_personal ตรวจแล้วว่าเป็นแชต
    # 1:1 ของนาย) จึงค้นปฏิทินส่วนตัวของนายรวมเข้ามา ผลลัพธ์ติดป้าย source ไว้
    # ให้ชั้นคำตอบติดป้าย [ปฏิทินส่วนตัว] แยกรายการได้ ถ้าดึงปฏิทินส่วนตัวพลาด
    # (เช่น นายถอนสิทธิ์แชร์ทีหลัง) ให้ถอยไปตอบจากปฏิทินครอบครัวอย่างเดียว
    # ห้ามล้มทั้งคำตอบ ส่วนปฏิทินครอบครัวพลาดยังโยน error ออกไปตามเดิม
    calendars = [(FAMILY_CALENDAR_ID, 'family')]
    if include_personal:
        calendars.append((PERSONAL_CALENDAR_ID, 'personal'))
    out = []
    for calendar_id, source_tag in calendars:
        try:
            res = service.events().list(
                calendarId=calendar_id,
                timeMin=now.isoformat(),
                timeMax=(now + timedelta(days=days)).isoformat(),
                singleEvents=True,
                orderBy='startTime',
                maxResults=max_results,
            ).execute()
        except Exception as e:
            if source_tag == 'personal':
                print(f"fetch_upcoming_events: personal calendar failed, family only: {e}")
                continue
            raise
        for e in res.get('items', []):
            s = e.get('start', {}).get('dateTime')
            if not s:
                continue  # ข้าม event แบบทั้งวัน (แบบเดียวกับตัวเตือน)
            out.append({
                'summary': e.get('summary', 'ไม่มีหัวข้อ'),
                'start': datetime.fromisoformat(s).astimezone(tz),
                'description': e.get('description', '') or '',
                'source': source_tag,
            })
    out.sort(key=lambda e: e['start'])
    return out

# ชื่อเดือนแบบเต็ม + ตัวย่อ — ใช้แปลงคำถามที่ระบุเดือนด้วยชื่อ (เพิ่ม 30 ต.ค. 2569)
# เคสจริง 30 ต.ค.: ถาม "วันพระเดือน พย มีวันไหนบ้าง" แต่โค้ดเดิมรู้จักแค่ เดือนนี้/เดือนหน้า
# เลยตกไปตอบแค่วันพระถัดไปวันเดียว ทั้งที่คำถามขอทั้งเดือน
THAI_MONTH_FULL = {
    'มกราคม': 1, 'กุมภาพันธ์': 2, 'มีนาคม': 3, 'เมษายน': 4, 'พฤษภาคม': 5, 'มิถุนายน': 6,
    'กรกฎาคม': 7, 'สิงหาคม': 8, 'กันยายน': 9, 'ตุลาคม': 10, 'พฤศจิกายน': 11, 'ธันวาคม': 12,
}
THAI_MONTH_DOTTED = {
    'ม.ค.': 1, 'ก.พ.': 2, 'มี.ค.': 3, 'เม.ย.': 4, 'พ.ค.': 5, 'มิ.ย.': 6,
    'ก.ค.': 7, 'ส.ค.': 8, 'ก.ย.': 9, 'ต.ค.': 10, 'พ.ย.': 11, 'ธ.ค.': 12,
}
THAI_MONTH_BARE = {
    'มค': 1, 'กพ': 2, 'มีค': 3, 'เมย': 4, 'พค': 5, 'มิย': 6,
    'กค': 7, 'สค': 8, 'กย': 9, 'ตค': 10, 'พย': 11, 'ธค': 12,
}

def parse_named_month(text, today):
    # หาเดือนที่ผู้ใช้ระบุด้วยชื่อในข้อความ → คืน (ปี ค.ศ., เดือน) หรือ None ถ้าไม่เจอชื่อเดือนชัด ๆ (ห้ามเดา)
    # ปี: ถ้าเดือนที่ระบุผ่านไปแล้วในปีนี้ ให้หมายถึงปีหน้า (เช่น ธ.ค. ถามถึง ม.ค.)
    m = re.search(r'เดือน\s*(\d{1,2})(?!\d)', text)
    if m:
        num = int(m.group(1))
        if 1 <= num <= 12:
            return (today.year + (1 if num < today.month else 0), num)
    for name in sorted(THAI_MONTH_FULL, key=len, reverse=True):
        if name in text:
            num = THAI_MONTH_FULL[name]
            return (today.year + (1 if num < today.month else 0), num)
    for name, num in THAI_MONTH_DOTTED.items():
        if name in text:
            return (today.year + (1 if num < today.month else 0), num)
    # ตัวย่อแบบไม่มีจุด (พย, ตค, ...) เสี่ยงชนคำอื่น เช่น พย ใน "พยายาม" — รับเฉพาะเมื่อตามหลังคำว่า "เดือน" มาติด ๆ
    # และตัวอักษรถัดไปต้องไม่ใช่ตัวอักษรไทย (กันชนคำที่ยาวกว่า)
    for name, num in THAI_MONTH_BARE.items():
        if re.search(r'เดือน\s*' + re.escape(name) + r'(?![\u0E00-\u0E7F])', text):
            return (today.year + (1 if num < today.month else 0), num)
    return None

# ชื่อวันในสัปดาห์ — ใช้แปลงคำถาม/คำถามต่อเนื่องที่ระบุวันด้วยชื่อ (เพิ่ม 30 ต.ค. 2569 รอบ 2)
# เคสจริงจากเทสต์สด 20:48: ถาม "กำหนดการพรุ่งนี้มีอะไรบ้าง" ตอบได้ แต่ถามต่อ "แล้ววันอาทิตย์หล่ะ" บอทเงียบ
# เพราะโค้ดไม่รู้จักชื่อวันเลย กฎ: วันชื่อนั้นคือวันที่จะถึงถัดไปของวันนั้น (รวมวันนี้ถ้าตรงวัน)
THAI_WEEKDAY_TO_NUM = {'วันอาทิตย์': 6, 'วันจันทร์': 0, 'วันอังคาร': 1, 'วันพุธ': 2, 'วันพฤหัสบดี': 3, 'วันศุกร์': 4, 'วันเสาร์': 5}

def parse_weekday_date(text, now):
    # คืน datetime 00:00 ของวันที่ตรงกับชื่อวันในข้อความ หรือ None ถ้าไม่มีชื่อวัน (ห้ามเดา)
    for name in sorted(THAI_WEEKDAY_TO_NUM, key=len, reverse=True):
        if name in text:
            delta = (THAI_WEEKDAY_TO_NUM[name] - now.weekday()) % 7
            return (now + timedelta(days=delta)).replace(hour=0, minute=0, second=0, microsecond=0)
    return None

def answer_wan_phra(text, events):
    tz = pytz.timezone('Asia/Bangkok')
    today = datetime.now(tz).date()
    wp = [e for e in events if 'วันพระ' in e['summary']]
    if not wp:
        return "ยังไม่มีข้อมูลวันพระในปฏิทินครอบครัวครับ"
    named = parse_named_month(text, today)
    if named:
        yy, mm = named
        rest = [e for e in wp if e['start'].year == yy and e['start'].month == mm]
        label = f"เดือน{THAI_MONTHS[mm]} {yy + 543}"
        if not rest:
            return f"{label} ไม่มีวันพระในปฏิทินครอบครัวครับ"
        header = f"🙏 วันพระที่เหลือใน{label}:" if (yy, mm) == (today.year, today.month) else f"🙏 วันพระใน{label}:"
        lines = [header]
        for e in rest:
            lines.append(f"• {fmt_thai_date(e['start'])} — {e['summary']}")
        return "\n".join(lines)
    if 'เดือนหน้า' in text:
        first_next = (today.replace(day=1) + timedelta(days=32)).replace(day=1)
        rest = [e for e in wp if e['start'].year == first_next.year and e['start'].month == first_next.month]
        if not rest:
            return f"เดือน{THAI_MONTHS[first_next.month]} {first_next.year + 543} ไม่มีวันพระในปฏิทินครอบครัวครับ"
        lines = [f"🙏 วันพระในเดือน{THAI_MONTHS[first_next.month]} {first_next.year + 543}:"]
        for e in rest:
            lines.append(f"• {fmt_thai_date(e['start'])} — {e['summary']}")
        return "\n".join(lines)
    if 'เดือนนี้' in text:
        rest = [e for e in wp if e['start'].year == today.year and e['start'].month == today.month]
        if not rest:
            return f"เดือน{THAI_MONTHS[today.month]}นี้ไม่มีวันพระเหลือแล้วครับ"
        lines = [f"🙏 วันพระที่เหลือในเดือน{THAI_MONTHS[today.month]} {today.year + 543}:"]
        for e in rest:
            lines.append(f"• {fmt_thai_date(e['start'])} — {e['summary']}")
        return "\n".join(lines)
    nxt = wp[0]
    delta = (nxt['start'].date() - today).days
    when = "วันนี้เลยครับ" if delta == 0 else ("พรุ่งนี้ครับ" if delta == 1 else f"อีก {delta} วันครับ")
    return f"🙏 {nxt['summary']} ถัดไปคือ {fmt_thai_date(nxt['start'])} — {when}"

def fetch_loy_krathong_events():
    # ดึงอีเวนต์ "ลอยกระทง" จากปฏิทินครอบครัว: ใช้ fetch_upcoming_events ตัวเดียว
    # กับงานถาม-ตอบอื่นแต่ขยายกรอบเป็น 370 วัน แล้วกรองชื่อที่มี "ลอยกระทง" เองในโค้ด
    # — วันลอยกระทงมีปีละครั้ง ถ้าถามล่วงหน้าไกล (เช่น ถามเดือนตุลาคม) กรอบปกติ
    # ~30 วันยังมองไม่เห็นอีเวนต์เดือนพฤศจิกายน ส่วน max_results=1000 เผื่อไว้กัน
    # อีเวนต์ประจำวัน (เปิดไฟหน้าบ้านทุกวัน ฯลฯ) ดันรายการจริงหลุด: ทั้งปีมีอีเวนต์
    # ขยายตัวราว 400–500 รายการ เพดานพันจึงพ้นสบาย
    # บทเรียนรอบเดียวกัน (เทสต์สด 22 พ.ย. 2569 07:54): รุ่นแรกใช้คำค้น q='ลอยกระทง'
    # ของ Calendar API หวังให้เซิร์ฟเวอร์กรองให้ ปรากฏว่าค้นไม่เจอสักรายการทั้งที่
    # อีเวนต์ "วันพระ (วันลอยกระทง)" มีอยู่จริง — ตัวค้นของ Google จับคำแบบทั้งคำ
    # ไม่ตัดคำภาษาไทยที่เขียนติดกันในชื่ออีเวนต์ งานกรองคำไทยจึงต้องทำเองฝั่งเรา
    # แบบเดียวกับที่โค้ดทั้งไฟล์ทำมาตลอด (เช่น กรอง 'วันพระ' ใน answer_wan_phra)
    events = fetch_upcoming_events(days=370, max_results=1000)
    return [e for e in events if 'ลอยกระทง' in e['summary']]

def answer_loy_krathong():
    # ตอบ "ลอยกระทงวันไหน" ตรง ๆ — เคสจริง 21 พ.ย. 2569 เย็น: นายถามในแชต 1:1 ว่า
    # "ลอยกระทงวันไหน" บอทไม่ตอบ ต้องถามอ้อมว่า "วันพระถัดไปวันไหน" ถึงได้คำตอบ
    # ทั้งที่อีเวนต์ในปฏิทินตั้งชื่อว่า "วันพระ (วันลอยกระทง)" อยู่แล้ว — ข้อมูลมีครบ
    # แค่ไม่มีทางเข้าถึงด้วยคำที่คนใช้จริง รอบนี้จึงผูกคำว่า ลอยกระทง เข้ากับอีเวนต์
    # นั้นตรง ๆ (โค้ดล้วน ไม่ผ่าน AI แบบเดียวกับ answer_wan_phra)
    tz = pytz.timezone('Asia/Bangkok')
    today = datetime.now(tz).date()
    try:
        events = fetch_loy_krathong_events()
    except Exception as e:
        print(f"Loy Krathong lookup failed: {e}")
        events = []
    if not events:
        return "ยังไม่มีข้อมูลวันลอยกระทงในปฏิทินครอบครัวครับ"
    nxt = events[0]
    delta = (nxt['start'].date() - today).days
    when = "วันนี้เลยครับ" if delta == 0 else ("พรุ่งนี้ครับ" if delta == 1 else f"อีก {delta} วันครับ")
    return f"🪔 วันลอยกระทงคือ {fmt_thai_date(nxt['start'])} — {when}"

# ปฏิทินวันหยุดทางการของ Google (ชื่อ "วันหยุดในไทย" ในบัญชีของนาย) เป็น
# ปฏิทินสาธารณะ — service account ของบอทอ่านตรงด้วย calendar id นี้ได้เลย
# ไม่ต้องมีใครแชร์ให้ และข้อมูลครบทั้งปี อัปเดตโดย Google เอง
HOLIDAYS_CALENDAR_ID = 'th.th#holiday@group.v.calendar.google.com'

# คำที่คนพิมพ์ถาม (ซ้าย) -> คำค้นในชื่ออีเวนต์ของปฏิทินวันหยุด (ขวา)
# ชื่อทางการบางวันไม่ตรงคำที่คนเรียกกัน เช่น วันแม่ = วันเฉลิมพระชนมพรรษา
# สมเด็จพระนางเจ้าสิริกิติ์ฯ จึงต้องมีตารางแปลคู่นี้ ส่วน "ปีใหม่" ใช้คำค้น
# สั้น ๆ เพราะชื่ออีเวนต์ของ Google สะกด "วันขื้นปีใหม่" (ขื้น) — ค้นด้วย
# "ปีใหม่" รอดทั้งสองสะกด (ตอนแสดงผลค่อยแก้ ขื้น->ขึ้น ให้)
HOLIDAY_KEYWORDS = [
    # "คริสมาส" ไม่การันต์คือสะกดที่คนพิมพ์จริง (แคปเทสต์ของนาย 22 พ.ย.
    # พิมพ์แบบนี้เป๊ะ) — ต้องรับทั้งสองสะกด ไม่งั้นคำถามจริงจะหลุดเงียบ
    ('คริสมาส', 'คริสต์มาส'),
    ('คริสต์มาส', 'คริสต์มาส'),
    ('ปีใหม่', 'ปีใหม่'),
    ('สงกรานต์', 'สงกรานต์'),
    # สะกดผิดยอดนิยมชุดเดียวจบ (เทสต์สด 22 พ.ย. 2569: นายพิมพ์ "สงการต์"
    # กับ "จักกรี" แล้วบอทเงียบทั้งคู่ — คนไทยสลับ กร/การันต์ กับสระอะ/ไม่มี
    # สระอะกันบ่อยในคำพวกนี้ เติมครั้งเดียวคลุมเคสจริง ไม่ต้องไล่ทุกวันหยุด)
    ('สงการต์', 'สงกรานต์'),
    ('ตรุษจีน', 'ตรุษจีน'),
    ('เข้าพรรษา', 'เข้าพรรษา'),
    ('ออกพรรษา', 'ออกพรรษา'),
    ('มาฆบูชา', 'มาฆบูชา'),
    ('มาฆะบูชา', 'มาฆบูชา'),
    ('วิสาขบูชา', 'วิสาขบูชา'),
    ('วิสาขะบูชา', 'วิสาขบูชา'),
    ('อาสาฬหบูชา', 'อาสาฬหบูชา'),
    ('อาสาฬหะบูชา', 'อาสาฬหบูชา'),
    ('วันแม่', 'สิริกิติ์'),
    ('วันพ่อ', 'ภูมิพลอดุลยเดช'),
    ('วันเด็ก', 'วันเด็ก'),
    ('วาเลนไทน์', 'วาเลนไทน์'),
    ('วันแรงงาน', 'แรงงาน'),
    ('ฉัตรมงคล', 'ฉัตรมงคล'),
    ('รัฐธรรมนูญ', 'รัฐธรรมนูญ'),
    ('วันสิ้นปี', 'สิ้นปี'),
    ('จักรี', 'จักรี'),
    ('จักกรี', 'จักรี'),
    ('ปิยมหาราช', 'ปิยมหาราช'),
]

def match_holiday_keyword(text):
    # คืน (คำที่คนถาม, คำค้นในชื่ออีเวนต์) ของวันหยุดแรกที่พบในข้อความ
    for ask, needle in HOLIDAY_KEYWORDS:
        if ask in text:
            return ask, needle
    return None

def is_bare_holiday_ask(text):
    # ถามวันหยุดแบบประโยคสั้น ๆ โดยไม่มีคำว่า "วันไหน/เมื่อไหร่" ปิดท้าย —
    # เคสจริง 22 พ.ย. 2569: นายพิมพ์ "แล้ววันสงกรานต์หละ" ต่อจากคำถามก่อน
    # บอทเงียบ เพราะกิ่งวันหยุดเดิมบังคับว่าต้องมีคำถามวันที่ชัด ๆ ถึงตอบ
    # ทั้งที่ในบทสนทนาต่อเนื่อง คนจะละคำถามไว้เหลือแค่ชื่อวันหยุดแบบนี้แหละ
    # เงื่อนไขกันแย่งงาน: ข้อความต้องสั้น (<= 25 ตัวอักษร) และไม่มีคำเรื่อง
    # นัด/ตาราง/รายการปน — ถ้ามี ให้ถือว่าถามเรื่องนัด ไม่ใช่วันหยุด
    # (เช่น "ปีใหม่มีนัดอะไรบ้าง" ต้องได้รายการนัด ไม่ใช่วันที่ของปีใหม่)
    t = text.strip()
    if not match_holiday_keyword(t):
        return False
    if any(w in t for w in ('นัด', 'ตาราง', 'กำหนดการ', 'แผน', 'อะไรบ้าง', 'กิจกรรม')):
        return False
    return len(t) <= 25

def fetch_holiday_events():
    # ดึงอีเวนต์วันหยุดกรอบ 370 วันจากปฏิทินวันหยุดของ Google ตรง ๆ
    # (ไม่ผ่าน fetch_upcoming_events ที่ผูกกับปฏิทินครอบครัว) — อีเวนต์
    # วันหยุดเป็นแบบทั้งวัน (start มีแค่วันที่) ต้องประกอบเวลาแบบเดียวกับ
    # โค้ดลอยกระทงรุ่นแก้ q และ timeMin ต้องเริ่มที่ต้นวันวันนี้ ไม่งั้น
    # ถามในวันหยุดพอดี อีเวนต์ของวันนี้ (เริ่มเที่ยงคืน) จะหลุดจากผลค้น
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    day0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    service = get_calendar_service()
    res = service.events().list(
        calendarId=HOLIDAYS_CALENDAR_ID,
        timeMin=day0.isoformat(),
        timeMax=(now + timedelta(days=370)).isoformat(),
        singleEvents=True,
        orderBy='startTime',
        maxResults=250,
    ).execute()
    out = []
    for e in res.get('items', []):
        s = (e.get('start') or {}).get('dateTime') or (e.get('start') or {}).get('date')
        if not s:
            continue
        if 'T' in s:
            start = datetime.fromisoformat(s).astimezone(tz)
        else:
            d = datetime.fromisoformat(s).date()
            start = tz.localize(datetime(d.year, d.month, d.day))
        out.append({
            'summary': e.get('summary', 'ไม่มีหัวข้อ'),
            'start': start,
            'description': e.get('description', '') or '',
        })
    return out

def answer_holiday(text):
    # ตอบ "วันหยุด X วันไหน" จากปฏิทินวันหยุดในไทยของ Google — เคสจริง
    # 22 พ.ย. 2569: นายถามต่อจากลอยกระทงว่า "วันคริสมาสวันไหน" กับ
    # "วันขึ้นปีใหม่วันไหน" แล้วบอทเงียบ เพราะสองวันนี้ไม่อยู่ในปฏิทิน
    # ครอบครัวเลย นายชี้เองว่าปฏิทินวันหยุดใน Google Calendar ของนายมีครบ
    # ทั้งปี ให้เชื่อมอันนั้นแทนการฝังตารางวันหยุดตายตัวไว้ในโค้ด
    # (โค้ดล้วน ไม่ผ่าน AI แบบเดียวกับ answer_loy_krathong)
    tz = pytz.timezone('Asia/Bangkok')
    today = datetime.now(tz).date()
    m = match_holiday_keyword(text)
    if not m:
        return None
    ask, needle = m
    try:
        events = fetch_holiday_events()
    except Exception as e:
        print(f"Holiday lookup failed: {e}")
        events = []
    cands = [e for e in events if needle in e['summary']]
    if 'อีฟ' in text:
        # ถามอีฟตรง ๆ (เช่น คริสต์มาสอีฟ) ให้ตอบตัวอีฟ ไม่ใช่ตัววันจริง
        eve = [e for e in cands if 'อีฟ' in e['summary']]
        if eve:
            cands = eve
    else:
        # ตัดตัวอีฟ/ตัวชดเชยออกเมื่อมีตัววันจริงอยู่ — ไม่งั้นถามคริสต์มาส
        # จะได้คำตอบเป็นอีฟ (24 ธ.ค.) เพราะมันมาก่อนวันจริง (25 ธ.ค.)
        plain = [e for e in cands if 'อีฟ' not in e['summary'] and 'ชดเชย' not in e['summary']]
        if plain:
            cands = plain
    if not cands:
        return f"ยังไม่มีข้อมูลวัน{ask}ในปฏิทินวันหยุดครับ"
    nxt = cands[0]
    # ชื่ออีเวนต์ของ Google สะกด "วันขื้นปีใหม่" — แก้เฉพาะตอนแสดงผล
    # ไม่ให้คนอ่านคิดว่าบอทพิมพ์ผิดเอง
    name = nxt['summary'].replace('ขื้น', 'ขึ้น')
    delta = (nxt['start'].date() - today).days
    when = "วันนี้เลยครับ" if delta == 0 else ("พรุ่งนี้ครับ" if delta == 1 else f"อีก {delta} วันครับ")
    return f"🎉 {name}คือ {fmt_thai_date(nxt['start'])} — {when}"

def schedule_window(text, now):
    # แปลงคำระบุช่วงเวลาในคำถามเป็นกรอบ [start, end) ตามขอบเขตปฏิทินจริง
    # (บทเรียน 22 ต.ค.: เดิมไม่มีกิ่ง "เดือนหน้า" คำถามเลยตกไปกรอบ default 14 วัน — นัดปลายเดือนถัดไปหลุดจากคำตอบหมด)
    # กิ่งรายวัน (เพิ่ม 23 ต.ค. 2026 เย็น): เดิมไม่มี วันนี้/พรุ่งนี้ เลย — คำถาม "พรุ่งนี้มีนัดอะไรไหม" ตกไปกรอบ
    # default 14 วัน แล้ว AI ต้องเดาเองว่ารายการไหนคือ "พรุ่งนี้" → ในกลุ่ม AI หยิบนัดวันจันทร์ที่ 26 มาตอบ
    # ทั้งที่พรุ่งนี้คือเสาร์ที่ 24 (ส่วน 1-1 ตอบถูกเพราะ AI เดาถูกครั้งนั้น) — วันต้องให้โค้ดกำหนด ไม่ใช่ให้ AI เดา
    today0 = now.replace(hour=0, minute=0, second=0, microsecond=0)
    if 'มะรืน' in text:
        start = today0 + timedelta(days=2)
        return start, start + timedelta(days=1)
    if 'พรุ่งนี้' in text:
        start = today0 + timedelta(days=1)
        return start, start + timedelta(days=1)
    if 'วันนี้' in text or 'คืนนี้' in text:
        return today0, today0 + timedelta(days=1)
    if 'เดือนหน้า' in text:
        first_next = (now.replace(day=1) + timedelta(days=32)).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        end = (first_next + timedelta(days=32)).replace(day=1)
        return first_next, end
    if 'เดือนนี้' in text:
        end = (now.replace(day=1) + timedelta(days=32)).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        return now, end
    named = parse_named_month(text, now)
    if named:
        yy, mm = named
        mstart = now.replace(year=yy, month=mm, day=1, hour=0, minute=0, second=0, microsecond=0)
        mend = (mstart + timedelta(days=32)).replace(day=1)
        # เดือนปัจจุบันเริ่มจากตอนนี้ ไม่ย้อนอดีต (แบบเดียวกับกิ่งเดือนนี้)
        return (now if (yy, mm) == (now.year, now.month) else mstart), mend
    wd = parse_weekday_date(text, now)
    if wd:
        return wd, wd + timedelta(days=1)
    if 'อาทิตย์หน้า' in text or 'สัปดาห์หน้า' in text:
        start = (now + timedelta(days=7 - now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        return start, start + timedelta(days=7)
    if 'อาทิตย์นี้' in text or 'สัปดาห์นี้' in text:
        end = (now + timedelta(days=7 - now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        return now, end
    return now, now + timedelta(days=14)

# ===== รอบ 26 ข้อ 5: คำสั่ง "สรุปนัดหาหมอทั้งหมด" แบบ deterministic (ไม่ผ่าน AI) =====
# เคสต้นทาง: ออดิตนัด รพ. ของอากง 12 พ.ย. 2569 — Muse ต้องเปิดปฏิทินเทียบเองทีละนัดถึง
# เห็นว่านัดหายไป 2 นัด (1 ธ.ค. นิวเคลียร์ไม่มีเวลา / 7 ม.ค. ศัลยกรรมบอทไม่ลงให้) เพราะในกลุ่ม
# ถามบอทแบบ "นัดหาหมอมีอะไรบ้างทั้งหมด" ไม่ได้: ทางถาม-ตอบตารางเดิม (answer_schedule_question)
# มีกรอบเวลาปริยายแค่ 14 วัน และให้ AI เลือกเล่าจากรายการ — ถามรวบข้ามหลายเดือนไม่มีทางครบ
# รอบนี้จึงแยกกิ่งเฉพาะคำสั่งนี้ออกมาก่อนทาง QA ปกติ: ดึงล่วงหน้า 180 วัน กรองเฉพาะ
# นัดการแพทย์ด้วย is_hospital_appointment — ตัวจำแนก "ชุดเดียว" กับที่ตัวเตือนใช้ตัดสิน
# นัด รพ. มาตั้งแต่รอบ 7/22 (ห้ามสร้างนิยามการแพทย์ชุดที่สอง ไม่งั้นสองระบบจะเห็น "นัดหมอ"
# ไม่ตรงกัน) แล้วตอบเป็นรายการเรียงตามเวลา (fetch_upcoming_events เรียง startTime ให้อยู่แล้ว)
# รูปแบบเวลาใช้ fmt_thai_datetime ตัวเดียวกับคำตอบตารางอื่น — โค้ดล้วนทุกขั้นตอน ไม่มี AI
# มาเลือกตัดรายการทิ้งแบบเคสที่ AI เคยตอบ "ไม่มีนัดลักษณะนั้น" ทั้งที่มีนัดอยู่ (รอบ 23)

MEDICAL_SUMMARY_SUBJECTS = ('หาหมอ', 'นัดหมอ', 'หมอนัด', 'พบหมอ', 'พบแพทย์',
                            'นัดโรงพยาบาล', 'นัด รพ', 'ใบนัด')
MEDICAL_SUMMARY_CUES = ('ทั้งหมด', 'สรุป', 'มีอะไรบ้าง', 'มีนัดอะไร', 'กี่นัด', 'ลิสต์', 'รายการ')

def is_medical_summary_request(text):
    # ประตูคำสั่งสรุปนัดหมอ: ต้องมีทั้ง "เรื่องนัดหมอ" และ "สัญญาณขอสรุปรวม" ในข้อความเดียว
    # — คำว่า หาหมอ/นัดหมอ ลำพัง (เช่น "พรุ่งนี้อากงหาหมอไหม") คือคำถามตารางปกติ
    # ให้ไหลไปทาง QA เดิม ไม่ใช่คำสั่งสรุป 180 วัน
    t = text or ''
    return (any(s in t for s in MEDICAL_SUMMARY_SUBJECTS)
            and any(c in t for c in MEDICAL_SUMMARY_CUES))

def answer_medical_summary(include_personal=False):
    # ตอบรายการนัดการแพทย์ทั้งหมดใน 180 วันข้างหน้า เรียงตามเวลา — ไม่มีนัดให้บอกชัดว่าไม่มี
    # รอบ 31: include_personal (เฉพาะแชต 1:1 ของนาย) รวมปฏิทินส่วนตัวของนายด้วย
    # รายการจากปฏิทินส่วนตัวติดป้าย [ปฏิทินส่วนตัว] ท้ายบรรทัด
    events = fetch_upcoming_events(days=180, max_results=250, include_personal=include_personal)
    meds = [e for e in events if is_hospital_appointment(e['summary'], e['description'])]
    cal_label = 'ปฏิทินครอบครัวและปฏิทินส่วนตัว' if include_personal else 'ปฏิทินครอบครัว'
    if not meds:
        return f"🏥 ใน 180 วันข้างหน้า ยังไม่มีนัดหาหมอ/นัดทางการแพทย์ใน{cal_label}ครับ"
    lines = [f"🏥 นัดหาหมอทั้งหมดใน 180 วันข้างหน้า ({len(meds)} นัด) ครับ"]
    for e in meds:
        line = f"• {fmt_thai_datetime(e['start'])} — {e['summary']}"
        if e.get('source') == 'personal':
            line += ' [ปฏิทินส่วนตัว]'
        lines.append(line)
    return "\n".join(lines)

# ===== รอบ 30 ข้อ 1: สรุปนัด "รายคน" (นัดของอากง / อานุกเหลือนัดอะไรบ้าง) =====
# เคสจริง 1 ธ.ค. 2569: ระหว่างอากงรอฉีดยาทำ Bone Scan ที่ รพ. นายอยากเช็กนัดที่เหลือ
# ของอากงกับอานุกเพื่อวางแผนดูแล เลยพิมพ์ถามบอทในแชต 1:1 ว่า "สรุปนัดอากง" — บอท
# ตีความเป็นโหมดสรุปนัดจากบทสนทนา (PLAN_TRIGGERS มีคำว่า "สรุปนัด") ตอบคนละเรื่อง
# ส่วนคำสั่งสรุปนัดหาหมอทั้งหมดของรอบ 26 ก็กรองรายคนไม่ได้ และตาราง FAMILY_ALIASES
# ไม่มีชื่อ "ธงไท" ซึ่งเป็นชื่อที่อีเวนต์ของอานุกใช้จริงในปฏิทินเกือบทุกนัด — จับคู่
# ด้วยตารางเดิมจะพลาดนัดอานุกไปเกือบหมด รอบนี้จึงมีกิ่ง deterministic ใหม่วาง "ก่อน"
# ทั้งสรุปนัดหมอรวมและโหมดสรุปนัดบทสนทนา: ข้อความที่มีชื่อคน + สัญญาณขอรายการนัด
# (เหลือ/สรุป/นัดของ/มีอะไรบ้าง ฯลฯ) และมีคำว่า "นัด" = ขอดูรายการนัดของคนนั้น —
# ดึง 180 วันชุดเดียวกับสรุปนัดหมอ แล้วกรองด้วยชุดชื่อจับคู่ของคนนั้น (รวมชื่อจริง
# ธงไท/เทียนชัย ที่ใบนัดและปฏิทินใช้) ตอบเป็นรายการเรียงเวลา โค้ดล้วนไม่ผ่าน AI
# กันแย่งโฟลว์อื่น: มีคำกริยาสร้างนัด (ลงนัด/สร้างนัด/ฝากนัด/ทำนัด/เพิ่มนัด) หรือ
# เป็นงานรูป (ใบนัด/จากรูป) ให้คืน None ปล่อยโฟลว์เดิมตัดสินเอง
PERSON_SUMMARY_PEOPLE = [
    # (ชื่อหลัก, ชื่อที่ใช้ "เรียกหา" ในข้อความถาม, ชื่อที่ใช้ "จับคู่" ในอีเวนต์)
    # ชุดจับคู่จงใจไม่ใส่ "พ่อ" — คำนี้กว้างเกินไปใน description (อาจหมายถึงพ่อของ
    # คนอื่นในบ้าน) ส่วนชุดเรียกหาใส่ได้เพราะมีสัญญาณขอรายการนัดค้ำอยู่อีกชั้น
    ('อากง', ['อากง', 'เทียนชัย', 'เชฟเทียน', 'พ่อ'],
     ['อากง', 'เทียนชัย', 'เชฟเทียน']),
    ('อานุก', ['อานุก', 'ธงไท', 'ช่างนุก'],
     ['อานุก', 'ธงไท', 'ช่างนุก']),
    ('อาหนุ่ย', ['อาหนุ่ย', 'หนุ่ย', 'ชัยพร'],
     ['อาหนุ่ย', 'หนุ่ย', 'ชัยพร']),
]
PERSON_SUMMARY_CUES = ('เหลือ', 'สรุป', 'ทั้งหมด', 'มีอะไรบ้าง', 'มีนัดอะไร', 'นัดอะไร',
                       'กี่นัด', 'ลิสต์', 'รายการ', 'นัดของ', 'ดูนัด', 'ขอดู')
PERSON_SUMMARY_BLOCKERS = ('ลงนัด', 'สร้างนัด', 'ฝากนัด', 'ทำนัด', 'เพิ่มนัด',
                           'ใบนัด', 'จากรูป')

def _squeeze_for_match(t):
    # รอบ 38: บีบข้อความให้เหลือ "โครง" ก่อนจับคู่ชื่อคน/คำใบ้ — ตัดอักขระหมวด
    # Cf (format ล่องหนทุกชนิด) และเครื่องหมายประกอบ (Mn/Me: วรรณยุกต์ สระบน/
    # ล่าง การันต์ ฯลฯ) ออก ใช้บีบ "ทั้งสองฝั่ง" (ข้อความที่ผู้ใช้พิมพ์ และชุด
    # คำค้น) ด้วยกฎเดียวกันเสมอ การจับคู่จึงไม่พังแม้ต้นทาง (LINE mention/
    # คีย์บอร์ด) แทรกอักขระประกอบแปลก ๆ กลางชื่อมา — ชุดชื่อของเราต่างกันที่
    # พยัญชนะและสระหลัก ไม่ได้ต่างกันที่เครื่องหมายประกอบ การบีบจึงไม่ทำให้
    # ชื่อชนกัน (เทสต์รอบ 38 เช็กชุดชื่อ/คำใบ้/ตัวกันพลาดหลังบีบไว้ครบ)
    return ''.join(c for c in (t or '')
                   if unicodedata.category(c) not in ('Cf', 'Mn', 'Me'))


def detect_person_summary_request(text):
    # คืนชื่อหลักของคนที่ถูกถาม หรือ None — ต้องครบ 3 ชั้น: มีคำว่า "นัด" + มีชื่อคน
    # + มีสัญญาณขอรายการ และไม่มีคำกริยาสร้างนัด/งานรูปปน (สงสัยให้ปล่อยโฟลว์เดิม)
    # รอบ 38: จับคู่บนข้อความบีบ (ดู _squeeze_for_match) — คำค้นทุกชุดบีบด้วยกฎเดียวกัน
    t = _squeeze_for_match(text)
    if _squeeze_for_match('นัด') not in t:
        return None
    if any(_squeeze_for_match(b) in t for b in PERSON_SUMMARY_BLOCKERS):
        return None
    if not any(_squeeze_for_match(c) in t for c in PERSON_SUMMARY_CUES):
        return None
    for canonical, ask_names, _match_names in PERSON_SUMMARY_PEOPLE:
        if any(_squeeze_for_match(n) in t for n in ask_names):
            return canonical
    return None

def answer_person_summary(person, hospital_only=False, include_personal=False):
    # รายการนัดของคนเดียวใน 180 วันข้างหน้า เรียงตามเวลา — จับคู่จากหัวข้อ +
    # รายละเอียดของอีเวนต์ด้วยชุดชื่อจับคู่ของคนนั้น (รวมชื่อจริงบนใบนัด)
    # ไม่มีนัดให้บอกชัดว่าไม่มี แบบเดียวกับสรุปนัดหมอรวมของรอบ 26
    # รอบ 31: include_personal (เฉพาะแชต 1:1 ของนาย) รวมปฏิทินส่วนตัวของนายด้วย
    # รายการจากปฏิทินส่วนตัวติดป้าย [ปฏิทินส่วนตัว] ท้ายบรรทัด
    match_names = next(m for c, _a, m in PERSON_SUMMARY_PEOPLE if c == person)
    events = fetch_upcoming_events(days=180, max_results=250, include_personal=include_personal)
    # รอบ 44: อีเวนต์จากปฏิทินส่วนตัวของนายจับคู่เฉพาะหัวข้อ ไม่ค้น description
    # (เคสจริง: IMC Webinar จากปฏิทินส่วนตัวโผล่ในรายการนัดของอานุก เพราะ
    # description มีชื่อคนอื่นปนอยู่) ปฏิทินครอบครัวค้นหัวข้อ+รายละเอียดตามเดิม
    mine = [e for e in events
            if any(n in (e['summary'] if e.get('source') == 'personal'
                         else f"{e['summary']} {e['description']}")
                   for n in match_names)]
    if hospital_only:
        mine = [e for e in mine
                if is_hospital_appointment(e['summary'], e['description'])]
    scope = 'นัดหาหมอ' if hospital_only else 'นัด'
    cal_label = 'ปฏิทินครอบครัวและปฏิทินส่วนตัว' if include_personal else 'ปฏิทินครอบครัว'
    if not mine:
        return f"🔍 ใน 180 วันข้างหน้า ยังไม่มี{scope}ของ{person}ใน{cal_label}ครับ"
    lines = [f"📋 {scope}ของ{person}ใน 180 วันข้างหน้า ({len(mine)} นัด) ครับ"]
    for e in mine:
        line = f"• {fmt_thai_datetime(e['start'])} — {e['summary']}"
        if e.get('source') == 'personal':
            line += ' [ปฏิทินส่วนตัว]'
        lines.append(line)
    return "\n".join(lines)

# ===== รอบ 35: ถาม-ตอบตารางนัดแบบ AI — กรองรายคนด้วยโค้ดก่อน + ล็อกตัวตนใน prompt =====
# เคสจริง 4 ธ.ค. 2569 09:54 น. (เทสต์สดในกลุ่มบ้านตั้งทอง หลังบอทย้ายไป service US
# และเส้นทาง AI กลับมาใช้ได้): นายถาม "มีนัดอากงวันไหนบ้าง" — ประโยคนี้ไม่มีคำใบ้
# ขอรายการแบบสรุป จึงไม่เข้าเกณฑ์สรุปนัดรายคนของรอบ 30 ไหลมาทางถาม-ตอบตารางปกติ
# (answer_schedule_question) ซึ่งเดิมส่งรายการอีเวนต์ "รวมทั้งบ้าน" ในช่วงที่ถามให้
# Gemini คัดแยกตามคนเอง ผลคือบอทตอบเปิดหัวว่า "นัดของอากง (นายธงไท)" — ธงไทคือ
# ชื่อจริงของอานุก ไม่ใช่อากง (อากงชื่อจริง เทียนชัย ตั้งทอง) แถมยกนัด รพ. ของอานุก
# ทั้งหมด (8 ธ.ค. คลินิกโรคระบบประสาท 10:30 / อาชีวเวชกรรม 13:00, 9 ธ.ค. เคมีบำบัด,
# 15 ธ.ค. MRI Brain) ไปเล่าเป็นนัดของอากง — นัด รพ. สลับคนแบบนี้พลาดแล้วมีต้นทุน
# จริง (คนในบ้านอาจเตรียมตัว/พาไปผิดคนผิดวัน) บทเรียนเดียวกับรอบ 30: งาน "คัดแยก
# ตามคน" ต้องทำด้วยโค้ด deterministic ก่อนเสมอ AI มีหน้าที่เรียบเรียงจากรายการ
# ที่กรองแล้วเท่านั้น ไม่ควรได้เห็นนัดของคนอื่นตั้งแต่ต้น ส่วนชื่อจริงในวงเล็บที่ AI
# เดาเติมเอง ให้ล็อกตัวตนตายตัวไว้ใน prompt และสั่งห้ามเดาเติมเองอีกชั้น
# ขอบเขตที่จงใจไม่แตะ: คำถามไม่ระบุคน = พฤติกรรมเดิมทุกอย่าง (ส่งรายการรวมให้ AI
# เล่า) และกิ่งโค้ดล้วน (วันพระ/ลอยกระทง/วันหยุด) ไม่ผ่านส่วนนี้อยู่แล้ว

# ชื่อจริงของคนในบ้าน — แหล่งเดียวสำหรับล็อกตัวตนใน prompt ของเส้นทางถาม-ตอบ
# (ถ้าบ้านมีสมาชิกเพิ่ม/แก้ชื่อ ให้แก้ที่นี่ที่เดียว โน้ตตัวตนสร้างจากตารางนี้)
PERSON_REAL_NAMES = {
    'อากง': 'เทียนชัย ตั้งทอง',
    'อานุก': 'ธงไท ตั้งทอง',
    'อาหนุ่ย': 'ชัยพร ตั้งทอง',
}
PERSON_IDENTITY_NOTE_FOR_AI = (
    'ข้อมูลตัวตนของคนในบ้าน (ตายตัว ห้ามสลับกันเด็ดขาด): '
    + ' / '.join(f'{k} คือ {v}' for k, v in PERSON_REAL_NAMES.items())
    + ' — ห้ามย้ายรายการนัดข้ามคนเด็ดขาด และห้ามเติมชื่อจริงในวงเล็บหรือ'
      'ชื่อ-นามสกุลที่ไม่มีอยู่ในรายการนัดที่ให้มาเอง ถ้ารายการไม่ได้ระบุ'
      'ชื่อจริงของใครไว้ ห้ามเดา')

def detect_person_in_schedule_question(text):
    # ตรวจว่าคำถามตารางนัด (ทาง QA ปกติ ไม่ใช่คำสั่งสรุปรายคนของรอบ 30) ระบุตัว
    # บุคคลไว้ "คนเดียว" หรือไม่ — ใช้ชุดชื่อเรียกหาเดียวกับ PERSON_SUMMARY_PEOPLE
    # ของรอบ 30 เพื่อให้นิยาม "ใครคือใคร" มีที่เดียวทั้งไฟล์ คืนชื่อหลักหรือ None
    # เงื่อนไขกันพลาด: (1) เจอชื่อครบ 2 คนขึ้นไป = คืน None ไม่กรอง (คำถามเทียบ
    # หลายคน เช่น "อากงกับอานุกมีนัดวันไหนบ้าง" ให้ตอบรวมเหมือนเดิม) (2) คำว่า
    # "พ่อ" นับเป็นอากงเฉพาะเมื่อไม่ใช่ "วันพ่อ" (วันพ่อแห่งชาติ) ไม่งั้นคำถาม
    # เรื่องวันหยุดจะโดนกรองผิดคน (3) ข้อความมีคำกริยาสร้างนัด/งานรูป (ชุด
    # PERSON_SUMMARY_BLOCKERS ของรอบ 30) ไม่กรอง — ปกติไม่ควรหลุดมาถึงทาง QA
    # อยู่แล้ว กันซ้ำไว้อีกชั้น
    # รอบ 38: จับคู่บนข้อความบีบ (ดู _squeeze_for_match) — ชื่อและเงื่อนไข "วันพ่อ" บีบด้วยกฎเดียวกัน
    t = _squeeze_for_match(text)
    if any(_squeeze_for_match(b) in t for b in PERSON_SUMMARY_BLOCKERS):
        return None
    found = []
    for canonical, ask_names, _match_names in PERSON_SUMMARY_PEOPLE:
        names = [_squeeze_for_match(n) for n in ask_names]
        if _squeeze_for_match('วันพ่อ') in t and _squeeze_for_match('พ่อ') in names:
            names.remove(_squeeze_for_match('พ่อ'))
        if any(n in t for n in names):
            found.append(canonical)
    return found[0] if len(found) == 1 else None

def filter_events_for_person(events, person):
    # กรองรายการอีเวนต์ให้เหลือเฉพาะของคนเดียว ด้วยชุดชื่อจับคู่ (match_names)
    # ชุดเดียวกับ answer_person_summary ของรอบ 30 — จับจากหัวข้อ + รายละเอียด
    # ของอีเวนต์ (ชื่อจริงบนใบนัดอยู่ใน description บ่อย) ใช้ร่วมกันทั้งสรุป
    # รายคนและทาง QA จะได้เห็น "นัดของใคร" ตรงกันเสมอ
    match_names = next(m for c, _a, m in PERSON_SUMMARY_PEOPLE if c == person)
    return [e for e in events
            if any(n in f"{e['summary']} {e['description']}" for n in match_names)]

def answer_schedule_question(text, include_personal=False):
    # รอบ 31: ป้ายขอบเขตปฏิทินของคำตอบ — โหมดรวมปฏิทินส่วนตัว (เฉพาะแชต 1:1
    # ของนาย) ต้องบอกชัดว่าคำตอบมาจากสองปฏิทิน ไม่ใช่ปฏิทินครอบครัวอย่างเดียว
    # ทั้งในข้อความ deterministic และใน prompt ที่ส่งให้ AI เรียบเรียง
    cal_label = 'ปฏิทินครอบครัวและปฏิทินส่วนตัว' if include_personal else 'ปฏิทินครอบครัว'
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    start, end = schedule_window(text, now)
    # ดึง event ให้ครอบคลุมกรอบที่ถามจริง (เดือนหน้าอาจไกลถึง ~62 วัน) + เผื่อ maxResults กัน event กิจวัตรรายวันดันรายการจริงหลุด
    fetch_days = max(30, (end - now).days + 1)
    events = fetch_upcoming_events(fetch_days, max_results=250, include_personal=include_personal)
    # คำถามวันพระตอบด้วยโค้ดล้วน ๆ (แม่นยำ ไม่ต้องใช้ AI)
    # รอบ 27: คำถามวันลอยกระทงก็โค้ดล้วน ๆ เช่นกัน — ต้องเช็กก่อนกิ่งวันพระ
    # เพราะชื่ออีเวนต์มีคำว่า "วันพระ" ปนอยู่ ("วันพระ (วันลอยกระทง)")
    if 'ลอยกระทง' in text:
        return answer_loy_krathong()
    # คำถามวันหยุดตอบจากปฏิทินวันหยุดของ Google — แย่งตอบได้สองกรณี:
    # มีคำถามเรื่อง "วันที่" ชัด ๆ (วันไหน/เมื่อไหร่/วันที่เท่าไหร่) หรือเป็น
    # ประโยคสั้น ๆ ที่มีแค่ชื่อวันหยุด (is_bare_holiday_ask) ไม่งั้นคำถาม
    # แบบ "ปีใหม่มีนัดอะไรบ้าง" จะโดนตอบวันที่แทนรายการนัด ทั้งที่เจตนา
    # คือถามนัดรอบวันหยุด ให้ไหลไปทางรายการนัดตามปกติ
    if match_holiday_keyword(text) and (any(c in text for c in ['วันไหน', 'เมื่อไหร่', 'เมื่อไร', 'วันที่เท่าไหร่', 'ตรงกับวัน']) or is_bare_holiday_ask(text)):
        return answer_holiday(text)
    if 'วันพระ' in text:
        return answer_wan_phra(text, events)
    if not events:
        return f"ช่วงนี้ยังไม่มีนัดอะไรใน{cal_label}เลยครับ"
    sel = [e for e in events if start <= e['start'] < end]
    if not sel:
        return f"ช่วงที่ถาม ยังไม่มีนัดใน{cal_label}ครับ"
    # รอบ 35: ถ้าคำถามระบุตัวบุคคลคนเดียว ให้กรองรายการด้วยโค้ดตรงนี้ก่อน —
    # ตั้งแต่จุดนี้ AI จะเห็นเฉพาะนัดของคนนั้นเท่านั้น ถ้าคนนั้นไม่มีนัดในช่วง
    # ที่ถาม ให้ตอบ "ไม่พบ" จากโค้ดทันที ห้ามส่งรายการรวมให้ AI ไปเสี่ยงเล่า
    # ข้ามคน และห้ามหยิบนัดของคนอื่นมาแทน (เคสจริง 4 ธ.ค. 2569: ถามนัดอากง
    # แต่บอทยกนัด รพ. ของอานุกมาตอบเป็นของอากง — ดูคอมเมนต์ประจำส่วนรอบ 35
    # เหนือฟังก์ชันนี้)
    asked_person = detect_person_in_schedule_question(text)
    # รอบ 36 (diagnostic): เก็บจำนวนก่อนกรอง + print ผลการกรองลง log ทุกครั้ง —
    # เคสเดียวกับ BOT_VERSION ข้างบน: ถ้า log โชว์ person=None หรือ after_filter
    # เท่ากับจำนวนก่อนกรองทั้งที่คำถามระบุคนชัด แปลว่าโค้ดที่รันอยู่ไม่ใช่ไฟล์นี้
    # ถ้า log โชว์ว่ากรองถูกแล้วแต่คำตอบยังสลับคน ปัญหาอยู่ปลายน้ำกว่านี้
    _qa_count_before = len(sel)
    if asked_person:
        sel = filter_events_for_person(sel, asked_person)
        if not sel:
            print(f"[QA] person={asked_person} window_events={_qa_count_before} after_filter=0 -> deterministic-none")
            return f"🔍 ช่วงที่ถาม ยังไม่มีนัดของ{asked_person}ใน{cal_label}ครับ"
    print(f"[QA] person={asked_person} window_events={_qa_count_before} after_filter={len(sel)} include_personal={include_personal}")
    # ยุบ event กิจวัตรที่ชื่อซ้ำกันเยอะ ๆ (เช่น เปิดไฟหน้าบ้านทุกวัน) ให้เหลือรายการเดียว กันคำตอบรก
    # ยกเว้น "วันพระ": ชื่อซ้ำกันทุกครั้งแต่เป็นคนละวันที่มีความหมาย — ยุบแล้วคำตอบจะเหลือแค่วันแรก
    # (เคสจริง 22 ต.ค.: ถามนัดเดือน พ.ย. คำตอบโผล่แค่วันพระ 3 กับ 24 พ.ย. เพราะ 9/17 โดนยุบ ส่วน 24 รอดเพราะชื่อต่างเป็น "วันพระ (วันลอยกระทง)")
    counts = {}
    for e in sel:
        counts[e['summary']] = counts.get(e['summary'], 0) + 1
    seen, listing_lines = set(), []
    for e in sel:
        dedupable = 'วันพระ' not in e['summary']
        if dedupable and e['summary'] in seen:
            continue
        seen.add(e['summary'])
        line = f"- {fmt_thai_datetime(e['start'])}: {e['summary']}"
        if e.get('source') == 'personal':
            line += ' [ปฏิทินส่วนตัว]'
        if e['description']:
            line += f" ({e['description']})"
        if dedupable and counts[e['summary']] > 1:
            line += f" [กิจวัตรซ้ำ {counts[e['summary']]} ครั้งในช่วงนี้]"
        listing_lines.append(line)
    listing = "\n".join(listing_lines)
    # ป้ายชื่อช่วงเวลาแบบ deterministic ให้ AI ใช้เรียกวันในคำตอบ — กัน AI เดาวัน/วันที่เอง
    # (เคส 23 ต.ค. 2026 เย็น: AI เรียกวันจันทร์ที่ 26 ว่า "พรุ่งนี้" ทั้งที่พรุ่งนี้คือเสาร์ที่ 24)
    if (end - start) == timedelta(days=1):
        window_label = fmt_thai_date(start)
    else:
        window_label = f"{fmt_thai_date(start)} ถึง {fmt_thai_date(end - timedelta(days=1))}"
    # ให้ AI ช่วยเรียบเรียงคำตอบจากรายการที่โค้ดคัดกรองตามช่วงเวลามาแล้ว — ตอบจากรายการนี้เท่านั้น
    # บทเรียนเคสจริง 23 ต.ค. 2026: คำถาม "วันนี้มีนัดหมายอะไรไหม" เคยโดน AI ตีความคำว่า "นัดหมาย" เป็นประเภทนัด
    # แล้วตอบว่าไม่มี ทั้งที่รายการมีนัดอยู่ (ส่วนประโยค "มีนัดอะไรไหม" ตอบถูก) — จึงต้อง (1) สั่งใน prompt ว่า
    # ห้ามคัดตามประเภท (2) temperature=0 กันคำตอบแกว่ง (3) มีตัวตรวจทานโค้ดจับคำตอบปฏิเสธทั้งที่รายการไม่ว่าง
    # รอบ 35: โน้ตขอบเขตบุคคลที่จะใส่ใน prompt — ถ้าโค้ดกรองรายคนให้แล้ว
    # (asked_person ไม่ว่าง) ต้องบอก AI ชัดว่ารายการถูกกรองมาแล้ว ห้ามคัดข้ามคน
    # ซ้ำอีกชั้น ส่วนคำถามไม่ระบุคนใช้โน้ต alias เดิม (ให้ AI รวมชื่อในกลุ่ม
    # เดียวกันตอนเล่า เช่น ถามอากงให้รวมรายการที่เขียนว่าเทียนชัยด้วย) ตามเดิม
    if asked_person:
        person_scope_note = (
            f'คำถามนี้ถามเฉพาะนัดของ{asked_person} — โค้ดกรองรายการข้างบนให้เหลือ'
            f'เฉพาะนัดของ{asked_person}แล้ว ตอบเฉพาะรายการเหล่านั้นเท่านั้น '
            'ห้ามพูดถึงหรือยกนัดของคนอื่นมาปนเด็ดขาด')
    else:
        person_scope_note = (
            ALIAS_NOTE_FOR_AI
            + ' — ถ้าคำถามเอ่ยถึงคนด้วยชื่อใดในกลุ่มเดียวกัน ให้ตอบจากรายการ'
              'ที่ใช้ชื่อใดก็ได้ในกลุ่มนั้น (เช่น ถาม "นัดอากง" ให้รวมรายการ'
              'ที่เขียนว่า เทียนชัย หรือ เชฟเทียน ด้วย)')
    QA_DENIAL_PHRASES = ('ไม่มีนัดลักษณะนั้น', 'ไม่มีข้อมูลนัดหมาย', 'ไม่มีนัดในช่วง', 'ไม่มีนัดอะไร', 'ไม่มีแผนในช่วง')
    if gemini_client:
        for attempt in range(2):
            try:
                response = gemini_client.models.generate_content(
                    model=GEMINI_MODEL,
                    config=types.GenerateContentConfig(temperature=0),
                    contents=f"""
คำถามจากสมาชิกในครอบครัว: "{text}"
ช่วงเวลาที่คำถามหมายถึง (โค้ดกำหนดให้แล้ว ใช้เรียกวันตามนี้เป๊ะ ๆ ห้ามเดาวันเอง): {window_label}

รายการนัดใน{cal_label} (เฉพาะช่วงที่เกี่ยวข้อง):
{listing}

ตอบคำถามเป็นภาษาไทย สั้น กระชับ เป็นกันเอง ใช้ข้อมูลจากรายการนัดข้างบนเท่านั้น ห้ามแต่งนัดที่ไม่มีในรายการเด็ดขาด
สำคัญ: คำว่า นัดหมาย / นัด / ตาราง / แผน ในคำถาม หมายถึงทุกรายการในรายการข้างบน โค้ดคัดตามช่วงเวลามาให้แล้ว
ห้ามคัดออกหรือปฏิเสธด้วยเหตุว่าไม่ตรงประเภทนัด — ถ้ารายการข้างบนมีรายการอยู่ ห้ามตอบว่าไม่มีเด็ดขาด ให้เล่าให้ครบทุกรายการ
เฉพาะกรณีที่ถามเจาะจงเรื่องใดเรื่องหนึ่ง (เช่น นัดหมอ) แล้วในรายการไม่มีเรื่องนั้นจริง ๆ ถึงตอบว่าไม่มีนัดลักษณะนั้นในช่วงนี้
{person_scope_note}
{PERSON_IDENTITY_NOTE_FOR_AI}
สำคัญเรื่องทิศของคำขอบใจ: บอทคือ "ฝ่ายเตือน/ฝ่ายตอบ" เสมอ ห้ามพูดว่า "ขอบใจที่เตือน" หรือ "ขอบคุณที่เตือน" เด็ดขาด เพราะนั่นคือประโยคที่คนพูดกับบอท ไม่ใช่บอทพูดกับคน (เคสจริง 8 พ.ย. 2569: คำตอบในกลุ่มมีประโยคนี้หลุดออกมา คนอ่านแล้วงงว่าใครเตือนใคร)
ขึ้นต้นคำตอบด้วย 📅 และลงท้ายประโยคด้วย "ครับ"
""",
                )
                ans = (response.text or "").strip()
                if ans:
                    # ตัวตรวจทาน (โค้ดล้วน): รายการไม่ว่างแต่ AI ปฏิเสธภาพรวม = ไม่เชื่อ ใช้คำตอบสำรองจากโค้ดแทน
                    if any(p in ans for p in QA_DENIAL_PHRASES):
                        print(f"Schedule Q&A guard: AI denied despite {len(sel)} event(s) in window, using fallback")
                        break
                    # รอบ 23 ข้อ 5: ตัวกรองคำขอบใจสลับฝั่ง — ค้นเทมเพลต deterministic ทั้งไฟล์
                    # แล้วไม่พบประโยค "ขอบใจที่เตือน" ที่ไหนเลย จุดเดียวที่บอทผลิตข้อความอิสระ
                    # เข้ากลุ่มคือคำตอบ Gemini ตรงนี้ (เคส 8 พ.ย. 2569 16:48) จึงกันซ้ำชั้นที่สอง
                    # ด้วยโค้ด: ตัดประโยคที่มีคำขอบใจทิศผิดออกก่อนส่งเสมอ แม้ prompt จะสั่งห้ามแล้ว
                    if 'ขอบใจที่เตือน' in ans or 'ขอบคุณที่เตือน' in ans:
                        print("Schedule Q&A guard: stripped role-swapped thanks sentence from AI answer")
                        ans = re.sub(r'[^.!?\n]*ขอบ(ใจ|คุณ)ที่เตือน[^.!?\n]*[.!?]?', '', ans).strip()
                        if not ans:
                            break
                    return ans
            except Exception as e:
                print(f"Schedule Q&A Gemini attempt {attempt+1} error: {e}")
    return "📅 นัดที่จะถึง:\n" + listing

# ===== บริบทถาม-ตอบต่อเนื่อง (เพิ่ม 30 ต.ค. 2569) =====
# เคสจริง 30 ต.ค.: อาหนุ่ยถาม "เดือนนี้มีวันพระอีกวันไหน" บอทตอบได้ แต่ถามต่อสั้น ๆ ว่า "เดือนพย ละ"
# บอทเงียบ เพราะประโยคต่อเนื่องไม่มีคำว่า วันพระ/นัด/ตาราง ให้ผ่านประตู QA และบอทไม่มีบริบทค้างอยู่เลย
# วิธีแก้แบบจำกัดขอบเขต: จำหัวข้อ QA ล่าสุดไว้ 5 นาที แยกตามกลุ่ม/ผู้ใช้ ถ้าข้อความถัดไปเป็นประโยคสั้น ๆ
# ที่พูดถึง "เดือน" (ชื่อเดือน/เดือนหน้า/เดือนนี้) ให้ถือว่าถามต่อเรื่องเดิม — รอบนี้รองรับเฉพาะหัวข้อวันพระ
# ซึ่งเป็นเคสจริงที่เจอ ส่วนหัวข้อตารางทั่วไปยังต้องถามแบบเต็มประโยคเหมือนเดิม (กันบอทเดาบริบทผิดเรื่อง)
LAST_QA = {'topic': None, 'scope': None, 'expires': None}
QA_FOLLOWUP_MINUTES = 5

def qa_scope(event):
    gid = getattr(event.source, 'group_id', None)
    return gid if gid else f"user:{event.source.user_id}"

def remember_qa(topic, scope):
    LAST_QA['topic'] = topic
    LAST_QA['scope'] = scope
    LAST_QA['expires'] = datetime.now(pytz.timezone('Asia/Bangkok')) + timedelta(minutes=QA_FOLLOWUP_MINUTES)

def qa_followup_question(text, scope):
    # ถ้าข้อความเป็นคำถามต่อเนื่องเรื่องวันพระ ให้ประกอบคำถามเต็มคืนมา ไม่ใช่ให้คืน None
    now = datetime.now(pytz.timezone('Asia/Bangkok'))
    if not LAST_QA.get('topic') or LAST_QA.get('scope') != scope:
        return None
    if not LAST_QA.get('expires') or now > LAST_QA['expires']:
        return None
    t = text.strip()
    if len(t) > 40:
        return None
    if any(v in t for v in QA_CREATE_VERBS) or is_image_summary_request(t):
        return None
    if LAST_QA['topic'] == 'wan_phra':
        if 'เดือน' not in t:
            return None
        if not (parse_named_month(t, now) or 'เดือนหน้า' in t or 'เดือนนี้' in t):
            return None
        return 'วันพระ' + t
    if LAST_QA['topic'] == 'schedule':
        # ถามต่อเนื่องเรื่องกำหนดการ (เพิ่มรอบ 2 จากเคส "แล้ววันอาทิตย์หล่ะ"): ประโยคสั้นที่อ้างถึงวัน
        # (ชื่อวัน/วันนี้/พรุ่งนี้/มะรืน) หรือเดือน ให้ผูกเข้ากรอบกำหนดการเดิม — วันให้โค้ดคำนวณเหมือนเดิม
        has_ref = (parse_weekday_date(t, now) is not None
                   or any(w in t for w in ['วันนี้', 'พรุ่งนี้', 'มะรืน'])
                   or (('เดือน' in t) and (parse_named_month(t, now) or 'เดือนหน้า' in t or 'เดือนนี้' in t)))
        if has_ref:
            return 'กำหนดการ' + t
    return None

# ===== โหมดสรุปนัดจากบทสนทนา (เพิ่ม 22 ต.ค. 2569) =====
# แนวคิด: AI เสนอร่าง คนในกลุ่มยืนยันก่อนเสมอ — บอทไม่มีสิทธิ์ลงปฏิทินเองจากบทสนทนา
# ขั้นตอน: พิมพ์ทริกเกอร์ → บอทอ่าน log บทสนทนาวันนี้ใน Sheets → Gemini สรุปนัดล่าสุดที่ตกลงกันจบ
#         → โพสต์ร่างในกลุ่ม → ใครพิมพ์ "โอเค/เพิ่ม" ภายใน 10 นาที ถึงลงปฏิทินจริง
PLAN_TRIGGERS = ['สรุปนัด', 'สรุปบทสนทนา', 'นัดนี้ลงปฏิทิน', 'สรุปแผนให้หน่อย']
CONFIRM_WORDS = {'โอเค', 'ok', 'okay', 'เพิ่ม', 'ตกลง', 'ยืนยัน', 'ลงเลย', 'เอาเลย', 'ได้เลย'}
REJECT_WORDS = {'ยกเลิก', 'ไม่เอา', 'ไม่ใช่', 'ไม่ต้อง', 'อย่าเพิ่ง'}
PENDING_PLAN = {'data': None, 'expires': None, 'group_id': None}

def normalize_short(text):
    t = text.strip().lower()
    # ตัดคำลงท้ายออกเพียงชั้นเดียว (กันเคส "ได้เลยครับ" โดนตัดสองชั้นจนเหลือ "ได้")
    for suf in ['นะครับ', 'นะคะ', 'ครับ', 'ค่ะ', 'นะ', 'เลย', 'จ้า', 'ฮะ']:
        if t.endswith(suf):
            t = t[:-len(suf)].strip()
            break
    return t.strip('!~. ')

def is_confirm_word(text):
    n = normalize_short(text)
    return len(n) <= 10 and n in CONFIRM_WORDS

def is_reject_word(text):
    n = normalize_short(text)
    return len(n) <= 10 and n in REJECT_WORDS

def fetch_chat_context(max_rows=80):
    # อ่านบันทึกบทสนทนาจากแท็บ log (บอทเขียนไว้ทุกข้อความอยู่แล้ว) — ใช้แถวของวันนี้ก่อน
    try:
        sheet = get_sheet()
        rows = sheet.get_all_values()
    except Exception as e:
        print(f"Fetch chat context error: {e}")
        return ""
    tz = pytz.timezone('Asia/Bangkok')
    today = datetime.now(tz).strftime('%Y-%m-%d')
    valid = [r for r in rows if len(r) >= 5 and r[0][:1].isdigit() and r[4].strip()]
    todays = [r for r in valid if r[0].startswith(today)]
    chosen = todays[-max_rows:] if len(todays) >= 3 else valid[-max_rows:]
    return "\n".join(f"[{r[0]}] {r[1]}: {r[4]}" for r in chosen)

def summarize_plan_from_chat(context):
    if not gemini_client or not context:
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    prompt = f"""วันนี้คือ {fmt_thai_datetime(now)} (วันที่ {now.strftime('%Y-%m-%d')} เวลา {now.strftime('%H:%M')})

ด้านล่างคือบันทึกบทสนทนาในกลุ่ม LINE ครอบครัว (แต่ละบรรทัด: [เวลา] ชื่อผู้ส่ง: เนื้อความที่ระบบสรุปไว้)
---
{context}
---
งานของคุณ: หา "แผนหรือนัดล่าสุดที่คนในกลุ่มตกลงกันจบแล้ว" จากบทสนทนานี้ (มีคนเสนอ แล้วมีคนตอบตกลง/โอเค/ได้เลย) — เลือกแผนที่ใหม่ที่สุดเพียงแผนเดียว

กฎ:
- ถ้าไม่เห็นแผนที่ตกลงกันชัดเจน ให้ตอบ {{"found": false}} เท่านั้น
- เวลาออกเดินทาง เช่น "ล้อหมุน 10:30" ให้ใช้เป็นเวลาเริ่มของนัด
- ถ้าไม่ระบุเวลาจบ ให้ end_time เป็น null
- แปลงวันที่เป็น YYYY-MM-DD โดยอิงวันปัจจุบันด้านบน ("พรุ่งนี้" = วันถัดไป)
- ห้ามแต่งรายละเอียดที่ไม่มีในบทสนทนา
- เรื่องชื่อคน: {ALIAS_RULE_FOR_AI} (ใช้กฎเดียวกันใน title และ participants)

ตอบเป็น JSON อย่างเดียวเท่านั้น รูปแบบ:
{{"found": true, "title": "ชื่อนัดสั้น ๆ", "date": "YYYY-MM-DD", "start_time": "HH:MM", "end_time": "HH:MM หรือ null", "location": "สถานที่ หรือ null", "details": "รายละเอียดสั้น ๆ", "participants": ["ชื่อผู้เกี่ยวข้อง"]}}"""
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
            raw = response.text.strip()
            if raw.startswith('```'):
                raw = raw.strip('`')
                if raw.lower().startswith('json'):
                    raw = raw[4:].strip()
            plan = json.loads(raw)
            if not plan.get('found'):
                return None
            # ตรวจรูปแบบขั้นต่ำก่อนเชื่อ AI
            datetime.strptime(plan['date'], '%Y-%m-%d')
            datetime.strptime(plan['start_time'], '%H:%M')
            if plan.get('end_time'):
                datetime.strptime(plan['end_time'], '%H:%M')
            return plan
        except Exception as e:
            print(f"Plan summary attempt {attempt+1} error: {e}")
            time.sleep(2)
    return None

def add_plan_to_calendar(plan):
    try:
        plan = dict(plan)
        plan['title'] = normalize_person_names(plan.get('title', ''))
        if plan.get('participants'):
            plan['participants'] = [normalize_person_names(p) for p in plan['participants']]
        service = get_calendar_service()
        tz = pytz.timezone('Asia/Bangkok')
        start_dt = tz.localize(datetime.strptime(f"{plan['date']}T{plan['start_time']}:00", '%Y-%m-%dT%H:%M:%S'))
        if plan.get('end_time'):
            end_dt = tz.localize(datetime.strptime(f"{plan['date']}T{plan['end_time']}:00", '%Y-%m-%dT%H:%M:%S'))
            if end_dt <= start_dt:
                end_dt = start_dt + timedelta(hours=2)
        else:
            end_dt = start_dt + timedelta(hours=2)
        desc_parts = []
        if plan.get('details'):
            desc_parts.append(plan['details'])
        if plan.get('participants'):
            desc_parts.append("ผู้เกี่ยวข้อง: " + ", ".join(plan['participants']))
        desc_parts.append("(นัดนี้บอทสรุปจากบทสนทนาในกลุ่ม และมีสมาชิกยืนยันก่อนลงปฏิทิน)")
        desc_parts.append(remind_marker([60]))
        event = {
            'summary': plan['title'],
            'description': "\n".join(desc_parts),
            'start': {'dateTime': start_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
            'end': {'dateTime': end_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
            'reminders': {'useDefault': False, 'overrides': [{'method': 'popup', 'minutes': 60}]},
        }
        if plan.get('location'):
            event['location'] = plan['location']
        result = service.events().insert(calendarId=FAMILY_CALENDAR_ID, body=event).execute()
        # จำนัดล่าสุดไว้เหมือน add_to_calendar (เพิ่ม 31 ต.ค. 2569 ข้อ 2): คำสั่งต่อเนื่องหลังนัดแบบสรุปแผน
        # เช่น "เพิ่มแจ้งเตือน..." และข้อความข้อมูลติดต่อที่ส่งตามมา จะได้ผูกกับนัดนี้ได้ ไม่ใช่เฉพาะนัดที่สร้างจาก parse ตรง ๆ
        LAST_EVENT['event_id'] = result.get('id')
        LAST_EVENT['summary'] = plan['title']
        LAST_EVENT['start_time'] = f"{plan['date']}T{plan['start_time']}:00"
        LAST_EVENT['reminders'] = [60]
        LAST_EVENT['scope'] = None
        LAST_EVENT['expires'] = datetime.now(pytz.timezone('Asia/Bangkok')) + timedelta(minutes=15)
        # หมายเหตุจากเคสจริง 22 ต.ค.: override การเตือนบางครั้งไม่ติดตอน insert (อีเวนต์แรกได้ useDefault แทน)
        # → ย้ำด้วย patch อีกรอบหลังสร้าง เพื่อให้เตือนก่อน 60 นาทีตามที่ประกาศในกลุ่ม
        try:
            service.events().patch(
                calendarId=FAMILY_CALENDAR_ID, eventId=result['id'],
                body={'reminders': {'useDefault': False, 'overrides': [{'method': 'popup', 'minutes': 60}]}},
            ).execute()
        except Exception as e:
            print(f"Reminder patch error: {e}")
        return result.get('htmlLink')
    except Exception as e:
        print(f"Error adding plan to calendar: {e}")
        return None

def format_plan_draft(plan):
    tz = pytz.timezone('Asia/Bangkok')
    d = datetime.strptime(plan['date'], '%Y-%m-%d')
    end_txt = f"–{plan['end_time']}" if plan.get('end_time') else ""
    lines = [
        "📋 **บอทสรุปนัดจากบทสนทนาให้แบบนี้ครับ**",
        f"📌 {plan['title']}",
        f"🗓 {fmt_thai_date(tz.localize(d))} เวลา {plan['start_time']}{end_txt} น.",
    ]
    if plan.get('location'):
        lines.append(f"📍 {plan['location']}")
    if plan.get('details'):
        lines.append(f"📝 {plan['details']}")
    if plan.get('participants'):
        lines.append("👥 " + ", ".join(plan['participants']))
    lines.append("🔔 เตือนก่อน 1 ชั่วโมง")
    lines.append('👉 พิมพ์ "โอเค" หรือ "เพิ่ม" ภายใน 10 นาทีเพื่อลงปฏิทิน — พิมพ์ "ยกเลิก" ถ้าไม่เอา')
    return "\n".join(lines)

def handle_plan_flow(event, msg_text):
    # คืนค่า True = จัดการข้อความนี้แล้ว (ส่ง reply แล้ว) — แต่ยังให้ไหลไปลง log ตามปกติ
    source = event.source
    group_id = getattr(source, 'group_id', None) or getattr(source, 'room_id', None) or getattr(source, 'user_id', None)
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    pending = PENDING_PLAN.get('data')
    if pending and PENDING_PLAN.get('expires'):
        if now > PENDING_PLAN['expires']:
            PENDING_PLAN['data'] = None
            pending = None
        elif PENDING_PLAN.get('group_id') == group_id:
            if is_reject_word(msg_text):
                PENDING_PLAN['data'] = None
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text="รับทราบครับ ไม่ลงนัดนี้ลงปฏิทิน"))
                return True
            if is_confirm_word(msg_text):
                link = add_plan_to_calendar(pending)
                PENDING_PLAN['data'] = None
                if link:
                    LAST_EVENT['scope'] = qa_scope(event)
                    d = tz.localize(datetime.strptime(pending['date'], '%Y-%m-%d'))
                    text = (f"📅 **ลงปฏิทินครอบครัวแล้วครับ!**\n"
                            f"📌 {pending['title']}\n"
                            f"🗓 {fmt_thai_date(d)} เวลา {pending['start_time']} น.\n"
                            f"🔔 บอทจะเตือนในกลุ่มก่อน 1 ชั่วโมงครับ")
                else:
                    text = "❌ ลงปฏิทินไม่สำเร็จ ลองพิมพ์ 'สรุปนัด' ให้บอททำร่างใหม่นะครับ"
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=text))
                return True
            return False  # ข้อความอื่นระหว่างรอร่าง — ปล่อย flow ปกติ ร่างยังรอต่อ
    if any(t in msg_text for t in PLAN_TRIGGERS):
        context = fetch_chat_context()
        plan = summarize_plan_from_chat(context)
        if not plan:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(
                text="🔍 เราดูบทสนทนาวันนี้แล้ว ยังไม่เจอนัดที่ตกลงกันจบแล้วครับ ถ้ามีแผน พิมพ์สั่งบอทแบบเดิม (เช่น 'นัดหมาย ...') ได้เลย"))
            return True
        PENDING_PLAN['data'] = plan
        PENDING_PLAN['expires'] = now + timedelta(minutes=10)
        PENDING_PLAN['group_id'] = group_id
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text=format_plan_draft(plan)))
        return True
    return False


# ===== รอบ 41: ประกาศตารางหลายรายการในข้อความเดียว (คิวข้อ 2 ตั้งแต่ 15 พ.ย.) =====
# เคสจริงเช้า 14 ธ.ค. 2569: อาหนุ่ยโพสต์แผนวัน 4 รายการในข้อความเดียว
# (- 10 โมงช่างหน้าต่างมา / - เที่ยง น้ำกินมาส่ง / - บ่ายสองซื้อข้าว... /
# - บ่ายสามครึ่งส่งอานุกไปทำงาน) บอทเงียบเพราะตัวแยกนัดเดิมจับนัดเดี่ยว
# นายเคาะ: บอททวนรายการให้เจ้าของโพสต์ยืนยันก่อนลงปฏิทิน reply-only
# รอรวมข้อความต่อเนื่อง 15-20 วิ (reply token อายุ ~30 วิ เกินนั้นทวนไม่ได้)
# ยืนยันโดยเจ้าของโพสต์เท่านั้น ไม่ยืนยัน = ทิ้งเงียบ ห้ามลงเองเด็ดขาด
# กันรายการซ้ำที่มีในปฏิทินแล้ว และตอนยืนยันให้เลือกช่องเตือน: ส่วนตัว
# (push หาคนแจ้งก่อน 30 นาที แบบเปิดไฟอากง รอบ 19) หรือกลุ่ม — พิมพ์
# "ตกลง" เฉย ๆ ไม่เลือก = default เตือนส่วนตัวคนแจ้ง (นายเคาะ 14 ธ.ค.
# โควตา push เหลือเยอะ เตือนส่วนตัวไม่รบกวนใคร ลองใช้ก่อน feedback ค่อยปรับ)
# การแยกเวลาใช้กฎ deterministic ล้วน ไม่ผ่าน AI: รูปแบบเวลาในประกาศตาราง
# ครอบครัวเป็นแบบแผนเดิม ๆ (X โมง/เที่ยง/บ่ายX/บ่ายXครึ่ง/HH:MM/X ทุ่ม/ตี X)
# เดาไม่ได้ = ไม่จับรายการนั้น ทริกเกอร์แคบ: ต้องมีรายการมีเวลาอย่างน้อย 3
# รายการในข้อความเดียว และเกือบทุกบรรทัดต้องเป็นรายการมีเวลา (ยอมหัวข้อ 1 บรรทัด)
ANNOUNCE_MERGE_SECONDS = 15
ANNOUNCE_CONFIRM_MINUTES = 10
PENDING_ANNOUNCE = {}
ANNOUNCE_LOCK = threading.Lock()
_THAI_NUM = {'หนึ่ง': 1, 'สอง': 2, 'สาม': 3, 'สี่': 4, 'ห้า': 5, 'หก': 6,
             'เจ็ด': 7, 'แปด': 8, 'เก้า': 9, 'สิบ': 10, 'สิบเอ็ด': 11, 'สิบสอง': 12}
_NUM = r'(\d{1,2}|สิบเอ็ด|สิบสอง|สิบ|หนึ่ง|สอง|สาม|สี่|ห้า|หก|เจ็ด|แปด|เก้า)'


def clean_line_text_preserve_lines(text):
    # รอบ 41: ล้างอักขระล่องหนหมวด Cf + NBSP แบบเดียวกับ split_bot_mention
    # (บทเรียนรอบ 37/38 ข้อความ LINE มีอักขระประกอบแทรกกลางคำ) แต่คงบรรทัด
    # ไว้ — split_bot_mention บีบช่องว่างรวมบรรทัดทิ้ง ประกาศหลายบรรทัดจึงต้อง
    # อ่านจากข้อความดิบที่ผ่านการล้างชุดนี้แทน ไม่งั้นรายการแยกไม่ออกเลย
    t = (text or '').replace(' ', ' ')
    return ''.join(c for c in t if unicodedata.category(c) != 'Cf')


def _num_value(s):
    return int(s) if s.isdigit() else _THAI_NUM.get(s)


def parse_announce_line(line):
    # แยก 1 บรรทัดประกาศ -> (ชม., นาที, ชื่อรายการ) หรือ None ถ้าไม่มีเวลา
    s = re.sub(r'^(?:[\-\*•·]\s*|\d+[\.\)]\s+)', '', (line or '').strip()).strip()
    if not s:
        return None
    half = 'ครึ่ง' in s
    # HH:MM / HH.MM น.
    m = re.match(r'^(\d{1,2})[:.](\d{2})\s*(?:น\.?)?\s*(.+)$', s)
    if m and int(m.group(1)) <= 23 and int(m.group(2)) <= 59:
        return int(m.group(1)), int(m.group(2)), m.group(3).strip()
    # เที่ยง / เที่ยงครึ่ง
    m = re.match(r'^เที่ยง(ครึ่ง)?\s*(.+)$', s)
    if m:
        return 12, 30 if m.group(1) else 0, m.group(2).strip()
    # บ่ายโมง / บ่ายสอง / บ่ายสามครึ่ง / บ่าย 2 โมงครึ่ง
    m = re.match(r'^บ่าย\s*(?:โมง|' + _NUM + r'\s*(?:โมง)?)(ครึ่ง)?\s*(.+)$', s)
    if m:
        n = _num_value(m.group(1)) if m.group(1) else 1
        if n and 1 <= n <= 6:
            return 12 + n, 30 if m.group(2) else 0, m.group(3).strip()
        return None
    # X ทุ่ม (หนึ่งทุ่ม=19 ... ห้าทุ่ม=23)
    m = re.match(r'^' + _NUM + r'\s*ทุ่ม(ครึ่ง)?\s*(.+)$', s)
    if m:
        n = _num_value(m.group(1))
        if n and 1 <= n <= 5:
            return 18 + n, 30 if m.group(2) else 0, m.group(3).strip()
        return None
    # ตี X (ตีห้า=05:00)
    m = re.match(r'^ตี\s*' + _NUM + r'(ครึ่ง)?\s*(.+)$', s)
    if m:
        n = _num_value(m.group(1))
        if n and 1 <= n <= 5:
            return n, 30 if m.group(2) else 0, m.group(3).strip()
        return None
    # X โมงเช้า / X โมงเย็น / X โมงครึ่ง / X โมง
    m = re.match(r'^' + _NUM + r'\s*โมง(เช้า|เย็น)?(ครึ่ง)?\s*(.+)$', s)
    if m:
        n = _num_value(m.group(1))
        if not n or n > 12:
            return None
        hh = n
        if m.group(2) == 'เย็น' and n <= 6:
            hh = 12 + n
        elif not m.group(2) and n <= 5:
            hh = 12 + n  # "สองโมง" ในประกาศแผนวัน = บ่ายสองเป็นหลัก
        return hh, 30 if m.group(3) else 0, m.group(4).strip()
    return None


def _announce_year_value(y, today):
    # ปีในหัวข้อประกาศ: พ.ศ. เต็ม (2569) / ค.ศ. เต็ม (2026) / สองหลัก
    # (69 = พ.ศ. 2569 ตามที่คนไทยเขียนวันที่กัน, 26 = ค.ศ. 2026)
    if y is None:
        return None
    y = int(y)
    if y >= 2400:
        return y - 543
    if y >= 1000:
        return y
    return (2500 + y - 543) if y >= 50 else 2000 + y


def detect_announce_target_date(header_lines, today):
    # รอบ 43: วันของแผนทั้งชุดอยู่ในหัวข้อประกาศ (เคสอาหนุ่ยบ่าย 14 ธ.ค.
    # 2569 โพสต์ "แผนงานอาหนุ่ย พรุ่งนี้" บอท r42 ไม่รู้จักคำว่าพรุ่งนี้
    # เลยตีเป็นวันนี้ ลงผิด 15:00/16:00 วันนี้ อาหนุ่ยต้องทักยกเลิกเอง)
    # คืน (วันที่เป้าหมาย, ระบุชัดไหม) — ไม่ระบุเลย = วันนี้ ไม่ชัด (ให้
    # ชุดที่แยกส่งหลายข้อความสืบทอดวันจากข้อความที่มีหัวข้อระบุวันได้)
    # ลำดับความเฉพาะ: วันที่เต็ม (15 ธ.ค. / 15/12) ชนะคำบอกวันสัมพัทธ์
    # เพราะเฉพาะกว่า ร่างทวนโชว์วันที่เต็มเสมอ เจ้าของโพสต์เห็นว่าตีความ
    # ผิดก็พิมพ์ "ไม่เอา" ได้ ไม่มีอะไรลงปฏิทินเงียบ ๆ
    header = ' '.join(header_lines or [])
    if not header.strip():
        return today, False
    # วันที่ + ชื่อเดือน/ตัวย่อเดือน เช่น 15 ธ.ค. / 15 ธันวาคม 2569
    month_names = dict(THAI_MONTH_FULL)
    month_names.update(THAI_MONTH_DOTTED)
    pat = '|'.join(re.escape(n) for n in sorted(month_names, key=len, reverse=True))
    m = re.search(r'(\d{1,2})\s*(?:' + pat + r')\s*(\d{4}|\d{2})?(?!\d)', header)
    if m:
        month = month_names[re.search(pat, m.group(0)).group(0)]
        year = _announce_year_value(m.group(2), today)
        try:
            cand = today.replace(year=year or today.year, month=month, day=int(m.group(1)))
        except ValueError:
            cand = None
        if cand:
            # ไม่ระบุปีและวันนั้นผ่านไปแล้วในปีนี้ = หมายถึงปีหน้า (กฎเดียว
            # กับ parse_named_month เดิม) ระบุปีชัดแล้วเคารพตามนั้นเป๊ะ
            if year is None and cand < today:
                cand = cand.replace(year=cand.year + 1)
            return cand, True
    # วันที่แบบตัวเลข 15/12 หรือ 15/12/69
    m = re.search(r'(?<!\d)(\d{1,2})/(\d{1,2})(?:/(\d{4}|\d{2}))?(?!\d)', header)
    if m and 1 <= int(m.group(2)) <= 12:
        year = _announce_year_value(m.group(3), today)
        try:
            cand = today.replace(year=year or today.year,
                                 month=int(m.group(2)), day=int(m.group(1)))
        except ValueError:
            cand = None
        if cand:
            if year is None and cand < today:
                cand = cand.replace(year=cand.year + 1)
            return cand, True
    # "วันที่ 15" ลอย ๆ = วันที่ 15 ของเดือนนี้ ผ่านไปแล้วเลื่อนเดือนหน้า
    m = re.search(r'วันที่\s*(\d{1,2})(?!\d)', header)
    if m:
        day = int(m.group(1))
        for add_months in (0, 1):
            y = today.year + (today.month - 1 + add_months) // 12
            mo = (today.month - 1 + add_months) % 12 + 1
            try:
                cand = today.replace(year=y, month=mo, day=day)
            except ValueError:
                continue
            if cand >= today:
                return cand, True
    # คำบอกวันสัมพัทธ์ จับบนข้อความบีบสองฝั่งตามบทเรียนรอบ 38 (อักขระ
    # ล่องหน/เครื่องหมายประกอบแทรกกลางคำว่าพรุ่งนี้ก็ยังจับได้)
    sq = _squeeze_for_match(header)
    for word, delta in (('มะรืน', 2), ('พรุ่งนี้', 1), ('วันนี้', 0)):
        if _squeeze_for_match(word) in sq:
            return today + timedelta(days=delta), True
    # ชื่อวันในสัปดาห์ (แผนวันอังคาร) = วันนั้นที่ใกล้ที่สุดรวมวันนี้
    # กฎเดียวกับ parse_weekday_date เดิม เพิ่มรูปสั้น วันพฤหัส ที่คนพิมพ์จริง
    weekday_names = dict(THAI_WEEKDAY_TO_NUM)
    weekday_names['วันพฤหัส'] = 3
    for name in sorted(weekday_names, key=len, reverse=True):
        if _squeeze_for_match(name) in sq:
            delta = (weekday_names[name] - today.weekday()) % 7
            return today + timedelta(days=delta), True
    return today, False


def _announce_item_date(item):
    # วันที่เป้าหมายของรายการ (ISO ใน item['target_date']) อ่านไม่ได้ = วันนี้
    try:
        return datetime.strptime(item.get('target_date') or '', '%Y-%m-%d').date()
    except Exception:
        return datetime.now(pytz.timezone('Asia/Bangkok')).date()


def _announce_date_label(day):
    # ป้ายวันสั้นโชว์ในร่างทวน/ยืนยัน เช่น อ. 15 ธ.ค. — เจ้าของโพสต์ต้อง
    # เห็นวันชัดก่อนยืนยัน บทเรียนเคสพรุ่งนี้ของอาหนุ่ยที่ลงผิดเป็นวันนี้
    return f"{THAI_WEEKDAYS_SHORT[day.weekday()]}. {day.day} {THAI_MONTHS_SHORT[day.month - 1]}"


def parse_announcement_items(text, now=None):
    # คืน list รายการ [{hh, mm, summary, target_date}] ถ้าเข้าข่ายประกาศ
    # ตาราง ไม่งั้น None — now ใช้ตัดสินวันจากหัวข้อ (พรุ่งนี้เทียบกับวันโพสต์)
    lines = [ln.strip() for ln in clean_line_text_preserve_lines(text).splitlines() if ln.strip()]
    if len(lines) < 3:
        return None
    items = []
    header_lines = []
    for ln in lines:
        parsed = parse_announce_line(ln)
        if parsed and parsed[2]:
            hh, mm, summary = parsed
            items.append({'hh': hh, 'mm': mm, 'summary': summary,
                          'assignee': detect_announce_assignee(summary),
                          'header_assignees': []})
        else:
            # รอบ 42: บรรทัดที่ไม่ใช่รายการคือหัวข้อ (ยอมได้ 1 บรรทัดตาม
            # ทริกเกอร์แคบเดิม) เก็บไว้หาชื่อเจ้าของแผนทั้งชุดข้างล่าง
            header_lines.append(ln)
    # รอบ 48: เคสจริงเย็น 26 ธ.ค. 2569 อาหนุ่ยประกาศนัดเดี่ยวในกลุ่ม
    # "29 ธ.ค. 69 / กินข้าวซอยบ้านม้ง ดอยปุย / แท็กอากง อานุก อาหนุ่ย /
    # ล้อหมุน 10 โมงเช้า" บอทเงียบเพราะประกาศตารางเดิมบังคับรายการมีเวลา
    # อย่างน้อย 3 รายการ นัดออกบ้านเดี่ยวจึงไม่เข้าทริกเกอร์ รับเฉพาะรูปแคบ
    # ที่มีวันชัด + คำว่าล้อหมุน + เวลา + กิจกรรม แล้วทวนร่างให้เจ้าของโพสต์
    # ยืนยันก่อนลงปฏิทินเหมือนประกาศตาราง ไม่ลงเองเงียบ ๆ
    today0 = (now or datetime.now(pytz.timezone('Asia/Bangkok'))).date()
    target0, explicit0 = detect_announce_target_date(lines, today0)
    depart_line = next((ln for ln in lines if 'ล้อหมุน' in _squeeze_for_match(ln) or 'ล้อหมุน' in ln), None)
    if explicit0 and depart_line:
        m = re.search(r'ล้อหมุน\s*(\d{1,2})(?:[:.](\d{2}))?\s*(โมงเช้า|โมงเย็น|โมง|น\.?)?', depart_line)
        activity = next((ln for ln in lines if ln != depart_line and not ln.startswith('@')
                         and not re.match(r'^\d{1,2}\s*(?:ธ\.ค\.|ม\.ค\.|ก\.พ\.|มี\.ค\.|เม\.ย\.|พ\.ค\.|มิ\.ย\.|ก\.ค\.|ส\.ค\.|ก\.ย\.|ต\.ค\.|พ\.ย\.)', ln)
                         and any(k in ln for k in ('กิน', 'ทาน', 'ไป', 'เที่ยว'))), None)
        if m and activity:
            hh = int(m.group(1)); mm = int(m.group(2) or 0)
            if m.group(3) == 'โมงเย็น' and hh <= 6:
                hh += 12
            if hh <= 23 and mm <= 59:
                people = detect_announce_header_people(lines)
                return [{'hh': hh, 'mm': mm, 'summary': f'ล้อหมุนไป{activity}',
                         'assignee': None, 'header_assignees': people,
                         'target_date': target0.isoformat(), 'date_explicit': True}]
    # ทริกเกอร์แคบ: อย่างน้อย 3 รายการ และบรรทัดที่ไม่ใช่รายการมีได้ไม่เกิน 1
    # (หัวข้ออย่าง "แผนวันนี้") — ข้อความคุยหลายบรรทัดทั่วไปจะไม่โดนจับ
    if len(items) < 3 or len(lines) - len(items) > 1:
        return None
    # รอบ 42: หัวข้อระบุชื่อคน (แผนงานอาหนุ่ยวันนี้) = คนนั้นเจ้าของแผน
    # ทั้งชุด ผูกชื่อไว้กับทุกรายการให้ตัวเตือนยิงหาทั้งคนโพสต์และคนใน
    # หัวข้อ ไม่มีชื่อในหัวข้อ = พฤติกรรม r41 เดิมทุกอย่าง
    header_people = detect_announce_header_people(header_lines)
    # รอบ 43: วันของแผนทั้งชุดจากหัวข้อเดียวกัน (พรุ่งนี้/มะรืน/วันที่ 15
    # ธ.ค.) ผูกเข้าทุกรายการ ไม่มีหัวข้อระบุวัน = วันนี้เหมือนเดิมทุกอย่าง
    today = (now or datetime.now(pytz.timezone('Asia/Bangkok'))).date()
    target_date, date_explicit = detect_announce_target_date(header_lines, today)
    for it in items:
        it['header_assignees'] = list(header_people)
        it['target_date'] = target_date.isoformat()
        it['date_explicit'] = date_explicit
    # เวลาในประกาศแผนวันเรียงขึ้นเสมอ — รายการที่เวลาถอยหลังและบวก 12 ชม.
    # แล้วเรียงต่อได้ ให้ตีความเป็นช่วงบ่าย (เช่น "2 โมง" หลังรายการเที่ยง)
    prev = -1
    for it in items:
        t = it['hh'] * 60 + it['mm']
        if t < prev and it['hh'] + 12 <= 23:
            it['hh'] += 12
            t += 12 * 60
        prev = max(prev, t)
    return items


# รอบ 41 ส่วนเสริม: ชื่อคนทำต้นรายการ -> env userId รายคนบน Render
# อากง fallback env เปิดไฟเดิม นายคือ ADMIN_USER_ID อยู่แล้ว คนอื่นยังไม่ตั้ง
# env = เตือนคนโพสต์แทน (resolve_announce_targets) ไม่เดา userId เองเด็ดขาด
ANNOUNCE_ASSIGNEE_ENV = {
    'อากง': ('ANNOUNCE_USER_ID_AKONG', 'LIGHT_REMINDER_USER_ID'),
    'อานุก': ('ANNOUNCE_USER_ID_ANUK',),
    'อาหนุ่ย': ('ANNOUNCE_USER_ID_NUI',),
}
ANNOUNCE_ASSIGNEE_NAMES = [
    ('อาหนุ่ย', ['อาหนุ่ย', 'หนุ่ย', 'ชัยพร']),
    ('อานุก', ['อานุก', 'ธงไท', 'ช่างนุก']),
    ('อากง', ['อากง', 'เชฟเทียน', 'เทียนชัย']),
    ('นาย', ['นาย', 'หนึ่ง', 'ชัยวัฒน์']),
]


def detect_announce_assignee(summary):
    # คนทำ = ชื่อคนอยู่ต้นรายการเท่านั้น (อาหนุ่ยซื้อข้าว) ชื่อกลางประโยคเป็น
    # กรรมไม่ใช่คนทำ (ส่งอานุกไปทำงาน คนทำคือคนโพสต์) จับบนข้อความบีบ
    # สองฝั่งตามบทเรียนรอบ 38 กันอักขระล่องหนแทรกกลางชื่อ
    sq = _squeeze_for_match(summary or '')
    for canonical, names in ANNOUNCE_ASSIGNEE_NAMES:
        for n in names:
            if sq.startswith(_squeeze_for_match(n)):
                return canonical
    return None


def detect_announce_header_people(header_lines):
    # รอบ 42: ชื่อคนในหัวข้อประกาศ = เจ้าของแผนทั้งชุด ต่างจากชื่อกลาง
    # รายการที่เป็นกรรม (ส่งอานุกไปทำงาน) หัวข้ออย่าง แผนงานอาหนุ่ยวันนี้
    # ไม่มีโครงประโยคกรรม ชื่อที่ปรากฏจึงหมายถึงเจ้าของแผน จับบนข้อความ
    # บีบสองฝั่งตามบทเรียนรอบ 38 และร่างทวนโชว์ชื่อให้เห็นก่อนยืนยันเสมอ
    # เจ้าของโพสต์เห็นว่าตีความผิดก็พิมพ์ ไม่เอา ได้ ไม่ลงเงียบ
    # ข้อยกเว้น: ชื่อเล่น หนึ่ง ของนายชนคำบอกจำนวน (แผนหนึ่งวัน) จึงไม่ใช้
    # จับจากหัวข้อ ใช้ นาย/ชัยวัฒน์ แทน
    sq = _squeeze_for_match(' '.join(header_lines or []))
    if not sq:
        return []
    found = []
    for canonical, names in ANNOUNCE_ASSIGNEE_NAMES:
        positions = [sq.find(_squeeze_for_match(n)) for n in names if n != 'หนึ่ง']
        positions = [pos for pos in positions if pos >= 0]
        if positions:
            found.append((min(positions), canonical))
    return [canonical for _, canonical in sorted(found)]


def _announce_person_uid(canonical):
    # ชื่อหลัก -> userId: นายคือ ADMIN_USER_ID คนอื่นอ่าน env รายคนบน
    # Render ยังไม่ตั้ง env = None (ผู้เรียกถอยไปเตือนคนโพสต์ ไม่เดาเอง)
    if canonical == 'นาย':
        return ADMIN_USER_ID
    for env_name in ANNOUNCE_ASSIGNEE_ENV.get(canonical, ()):
        uid = os.environ.get(env_name)
        if uid:
            return uid
    return None


def resolve_announce_targets(item, owner_id):
    # รายชื่อผู้รับเตือนส่วนตัวของรายการ: คนโพสต์เสมอ + คนในหัวข้อประกาศ
    # (รอบ 42 เจ้าของแผนทั้งชุด) + คนทำต้นรายการ (รอบ 41) เฉพาะคนที่รู้
    # userId ไม่ระบุชื่อเลย/ยังไม่ตั้ง env = เหลือคนโพสต์คนเดียวตาม default
    # ที่นายเคาะ ผู้รับซ้ำตัดเหลือครั้งเดียว (อาหนุ่ยโพสต์แผนของตัวเอง หรือ
    # ชื่อในหัวข้อซ้ำชื่อต้นรายการ) โควตา push นับรายคนรับจึงไม่เปลือง
    targets = [owner_id]
    names = list(item.get('header_assignees') or [])
    if item.get('assignee') and item['assignee'] not in names:
        names.append(item['assignee'])
    for canonical in names:
        uid = _announce_person_uid(canonical)
        if uid and uid not in targets:
            targets.append(uid)
    return targets


def announcement_existing_match(item, day_events):
    # รายการนี้มีในปฏิทินแล้วไหม: เวลาเริ่มตรงกัน + ชื่อซ้อนกัน (บีบสองฝั่ง
    # ตามบทเรียนรอบ 38) — กันลงซ้ำทั้งตอนทวนร่างและตอนยืนยันสร้างจริง
    sq = _squeeze_for_match(item['summary'])
    for e in day_events or []:
        st = e.get('start_dt')
        if not st or st.hour != item['hh'] or st.minute != item['mm']:
            continue
        esq = _squeeze_for_match(e.get('summary', ''))
        if sq and esq and (sq in esq or esq in sq):
            return e
        # รอบ 50: เคสจริงเย็น 26 ธ.ค. 2569 นัดดอยปุยเวลา 10:00 น. ซ้ำกับ
        # อีเวนต์เดิมหัวข้อทั่วไป "นัดหมาย" เวลาเดียวกัน แต่ชื่อไม่ซ้อนกันเลย
        # ด่านเดิมจึงปล่อยลงซ้ำ หัวข้อทั่วไปล้วนไม่มีข้อมูลพอแยกนัด จึงถือว่า
        # เวลาเริ่มตรงกันคือรายการเดียวกันไว้ก่อน เจ้าของร่างเห็นคำเตือนซ้ำ
        # ในร่างทวนและตัดสินใจไม่ลงได้ ไม่มีการลบรายการเดิมอัตโนมัติ
        generic = {_squeeze_for_match(x) for x in ('นัดหมาย', 'นัด', 'กำหนดการ')}
        if sq in generic or esq in generic:
            return e
    return None


def format_announcement_draft(items, dup_items, past_items, sender_name):
    # รอบ 43: โชว์วันที่เต็มในหัวเรื่อง + ป้ายวันสั้นทุกรายการ เจ้าของโพสต์
    # ตรวจได้ก่อนยืนยันว่าแผนลงวันไหน (เคสพรุ่งนี้อาหนุ่ยลงผิดเป็นวันนี้
    # เพราะร่างเดิมโชว์แต่เวลา ไม่มีวันให้เห็นเลย)
    all_items = list(items) + list(dup_items) + list(past_items)
    days = sorted({_announce_item_date(it) for it in all_items})
    date_text = ' / '.join(fmt_thai_date(datetime(d.year, d.month, d.day)) for d in days)
    lines = [f"📋 **เห็นประกาศตารางของ{sender_name}ครับ — {date_text} ทวนให้แบบนี้**"]
    for it in items:
        # รอบ 42: โชว์ทั้งคนในหัวข้อและคนทำต้นรายการ เจ้าของโพสต์ตรวจได้
        # ก่อนยืนยันว่าใครจะโดนเตือนบ้าง ไม่มีการเตือนใครเงียบ ๆ
        names = list(it.get('header_assignees') or [])
        if it.get('assignee') and it['assignee'] not in names:
            names.append(it['assignee'])
        who = (f" (คนทำ: {'+'.join(names)} — เตือนส่วนตัวคนประกาศ+คนทำ)"
               if names else " (เตือนคนประกาศ)")
        lines.append(f"• {_announce_date_label(_announce_item_date(it))} {it['hh']:02d}:{it['mm']:02d} น. {it['summary']}{who}")
    for it in dup_items:
        lines.append(f"• {_announce_date_label(_announce_item_date(it))} {it['hh']:02d}:{it['mm']:02d} น. {it['summary']} (มีในปฏิทินแล้ว ไม่ลงซ้ำ)")
    for it in past_items:
        lines.append(f"• {_announce_date_label(_announce_item_date(it))} {it['hh']:02d}:{it['mm']:02d} น. {it['summary']} (ผ่านเวลาไปแล้ว ไม่ลง)")
    lines.append('👉 เจ้าของประกาศพิมพ์ "ส่วนตัว" = ลงปฏิทิน + เตือนส่วนตัวก่อน 30 นาที')
    lines.append('พิมพ์ "กลุ่ม" = ลงปฏิทิน + เตือนในกลุ่ม / พิมพ์ "ตกลง" = ส่วนตัว (ค่าเริ่มต้น)')
    lines.append('พิมพ์ "ไม่เอา" ถ้าไม่ลง — ไม่ตอบภายใน 10 นาที บอททิ้งร่างเงียบ ๆ ครับ')
    return "\n".join(lines)


def _post_announcement_draft(group_id, now=None):
    # ครบช่วงรอรวม 15 วิ: ทวนร่างด้วย reply token ของข้อความแรก (reply-only
    # ห้าม push แทนถ้า token หมดอายุ — ทิ้งเงียบตามกติกาคิวข้อ 2)
    with ANNOUNCE_LOCK:
        pend = PENDING_ANNOUNCE.get(group_id)
        if not pend or pend.get('stage') != 'collect':
            return
        pend['stage'] = 'confirm'
        pend['expires'] = (now or datetime.now(pytz.timezone('Asia/Bangkok'))) + timedelta(minutes=ANNOUNCE_CONFIRM_MINUTES)
        items = list(pend['items'])
        token = pend['reply_token']
        sender_name = pend.get('sender_name') or 'ผู้ประกาศ'
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    # รอบ 43: กันซ้ำและตัดสินผ่านเวลาเทียบ "วันเป้าหมายของรายการ" ไม่ใช่
    # วันนี้เสมอ — แผนพรุ่งนี้รายการเช้า 7.00 ไม่ใช่ของผ่านเวลา (ต้นเหตุ
    # เคสอาหนุ่ย: รายการเช้าถึงบ่ายโมงของพรุ่งนี้โดนตัดทิ้งหมด เหลือลง
    # วันนี้ผิด ๆ สองรายการ) ดึงอีเวนต์รายวันเป้าหมายครั้งเดียวต่อวัน
    events_by_day = {}
    fresh, dup_items, past_items = [], [], []
    for it in items:
        day = _announce_item_date(it)
        if day not in events_by_day:
            events_by_day[day] = fetch_events_on_day(day)
        start_dt = tz.localize(datetime(day.year, day.month, day.day, it['hh'], it['mm']))
        if announcement_existing_match(it, events_by_day[day]):
            dup_items.append(it)
        elif start_dt <= now:
            past_items.append(it)
        else:
            fresh.append(it)
    with ANNOUNCE_LOCK:
        pend = PENDING_ANNOUNCE.get(group_id)
        if not pend or pend.get('stage') != 'confirm':
            return
        pend['items'] = fresh
        if not fresh:
            PENDING_ANNOUNCE.pop(group_id, None)
    text = format_announcement_draft(fresh, dup_items, past_items, sender_name)
    if not fresh:
        text = "📋 รายการประกาศตารางมีในปฏิทินแล้วหรือผ่านเวลาไปแล้วทั้งหมดครับ ไม่ลงซ้ำให้ครับ"
    try:
        line_bot_api.reply_message(token, TextSendMessage(text=text))
        print(f"[r43-announce] draft posted group={group_id} fresh={len(fresh)} dup={len(dup_items)} past={len(past_items)}")
    except Exception as e:
        print(f"[r43-announce] draft reply failed (token expired?): {e} — dropped silently")
        with ANNOUNCE_LOCK:
            PENDING_ANNOUNCE.pop(group_id, None)


# ===== รอบ 45: ประกาศไปนอนค้าง (สัมมนา/อบรม/ไม่อยู่หลายวัน) =====
# เคสจริงบ่าย 15 ธ.ค. 2569: อาหนุ่ยโพสต์ในกลุ่มพร้อมภาพกำหนดการสัมมนา
# "@เชฟเทียน @Snukie *_* เสาร์นี้อาหนุ่ยไปสัมมนานะครับ นอน 1 คืนกลับอาทิตย์เช้า"
# (สัมมนาภาควิชาคณิตศาสตร์ มช. 19-20 ธ.ค. นอน 1 คืน) บอทเงียบสนิทเพราะ
# ประกาศแบบนี้ไม่มีเวลาเริ่มชัดเจนและเป็นช่วงข้ามวัน ไม่เข้าทั้งตัวแยกนัดเดี่ยว
# และประกาศตาราง r41-r43 — ทั้งที่เรื่อง "คนหลักของบ้านไม่อยู่คืนเสาร์" คือ
# ข้อมูลที่บ้านต้องใช้วางแผนดูแลอานุกแทนมากที่สุด
# นายเคาะจังหวะเตือนเย็น 15 ธ.ค.: ไม่ใช้ push กลุ่มเลย — เช้าวันศุกร์สรุปกลุ่ม
# บอกว่าพรุ่งนี้อาหนุ่ยไม่อยู่ (หัวข้อพรุ่งนี้ต้องเตรียม) เช้าวันเสาร์ push ส่วนตัว
# เตือนอาหนุ่ยก่อนออกเดินทางอย่างเดียว + สรุปกลุ่มบอกสุดสัปดาห์นี้อาหนุ่ยไม่อยู่
# เช้าวันอาทิตย์สรุปกลุ่มบอกวันนี้อาหนุ่ยกลับบ้าน (บรรทัดสรุปเช้าอยู่ที่
# overnight_morning_line) โฟลว์ยืนยันใช้ร่างทวนเจ้าของโพสต์แบบ r41-r43:
# ไม่ยืนยันภายใน 10 นาทีทิ้งเงียบ ห้ามลงปฏิทินเองเด็ดขาด การจับประกาศเป็น
# กฎ deterministic ล้วน ไม่ผ่าน AI ตัดสิน
_OVERNIGHT_WEEKDAYS = {'จันทร์': 0, 'อังคาร': 1, 'พุธ': 2, 'พฤหัสบดี': 3,
                       'พฤหัส': 3, 'ศุกร์': 4, 'เสาร์': 5, 'อาทิตย์': 6}
_OVERNIGHT_WD_PAT = r'(?:วัน)?(พฤหัสบดี|พฤหัส|จันทร์|อังคาร|พุธ|ศุกร์|เสาร์|อาทิตย์)(?:นี้|หน้า)?'
# คำบอกว่าเป็นเรื่องผ่านไปแล้ว/คำถาม — ไม่ใช่ประกาศแผนข้างหน้า ไม่จับเด็ดขาด
_OVERNIGHT_BLOCKERS = ('ที่แล้ว', 'เมื่อวาน', 'เมื่อคืน', 'ไปมาแล้ว', 'กลับมาแล้ว',
                       'กลับถึงบ้านแล้ว', 'ไหม', 'มั้ย', 'หรือเปล่า', 'กี่คืน')


def _overnight_next_weekday(today, weekday, strictly_after=False):
    delta = (weekday - today.weekday()) % 7
    if delta == 0 and strictly_after:
        delta = 7
    return today + timedelta(days=delta)


def parse_overnight_announcement(text, now=None):
    # คืน dict {person, kind, depart, return, nights, return_part} ถ้าเข้า
    # ข่ายประกาศนอนค้าง ไม่งั้น None — ทริกเกอร์แคบ: ต้องมีสัญญาณนอนค้าง
    # (นอน N คืน/นอนค้าง/ค้างคืน) คู่กับสัญญาณเดินทาง (ไปสัมมนา/ไปอบรม/...)
    # หรือสัญญาณวันกลับ (กลับ<วัน>) อย่างใดอย่างหนึ่ง คุยเรื่องสัมมนาเฉย ๆ
    # ไม่มีนอนค้าง = ไม่จับ (กันบอทแทรกวงคุยครอบครัว)
    tz = pytz.timezone('Asia/Bangkok')
    today = (now or datetime.now(tz)).date()
    # ตัด @mention นำหน้าออกก่อน — เคสจริงอาหนุ่ยแท็ก @เชฟเทียน (อากง) กับ
    # @Snukie เป็นผู้รับสาร ไม่ใช่คนเดินทาง ถ้าไม่ตัดจะจับอากงเป็นคนไปแทน
    t = re.sub(r'@\S+', ' ', clean_line_text_preserve_lines(text or ''))
    t = ' '.join(t.split())
    if not t or any(b in t for b in _OVERNIGHT_BLOCKERS):
        return None
    m_nights = re.search(r'นอน\s*(\d{1,2}|หนึ่ง|สอง|สาม|สี่|ห้า)\s*คืน', t)
    has_overnight = bool(m_nights) or 'นอนค้าง' in t or 'ค้างคืน' in t
    if not has_overnight:
        return None
    nights = _num_value(m_nights.group(1)) if m_nights else 1
    m_kind = re.search(r'ไป\s*(สัมมนา|อบรม|ประชุม|เที่ยว|ทำงาน|ต่างจังหวัด|ธุระ)', t)
    m_return = re.search(r'กลับ\s*' + _OVERNIGHT_WD_PAT + r'\s*(เช้า|บ่าย|เย็น|ค่ำ)?', t)
    m_return_rel = re.search(r'กลับ\s*(พรุ่งนี้|มะรืน)', t)
    if not m_kind and not m_return and not m_return_rel and 'ไม่อยู่' not in t:
        return None
    kind = m_kind.group(1) if m_kind else 'เดินทาง'
    # คนเดินทาง = ชื่อคนที่อยู่ใกล้ก่อนคำว่าไป<กิจกรรม> ที่สุด (อาหนุ่ยไปสัมมนา)
    # ไม่มีชื่อ = คนโพสต์เดินทางเอง (ผู้เรียกเติมชื่อผู้ประกาศให้)
    person = None
    anchor = m_kind.start() if m_kind else len(t)
    best_pos = -1
    for canonical, names in ANNOUNCE_ASSIGNEE_NAMES:
        for n in names:
            if n == 'หนึ่ง':
                continue  # ชนคำบอกจำนวนแบบเดียวกับหัวข้อประกาศ r42
            pos = t.rfind(n, 0, anchor)
            if pos > best_pos:
                best_pos, person = pos, canonical
    # วันไป: อ่านจากส่วนก่อนคำว่ากลับ (เสาร์นี้/พรุ่งนี้/วันที่เต็ม) ใช้ตัวจับวัน
    # ชุดเดียวกับหัวข้อประกาศตาราง r43 — ไม่มีสัญญาณวันไปเลย ให้อนุมานจาก
    # วันกลับลบจำนวนคืน (กลับอาทิตย์ นอน 1 คืน = ไปเสาร์)
    depart_segment = t[:m_return.start()] if m_return else t
    depart, depart_explicit = detect_announce_target_date([depart_segment], today)
    return_date = None
    return_part = ''
    if m_return:
        return_part = m_return.group(2) or ''
        ret_wd = _OVERNIGHT_WEEKDAYS[m_return.group(1)]
        if depart_explicit:
            cand = depart + timedelta(days=nights)
            return_date = cand if cand.weekday() == ret_wd else \
                _overnight_next_weekday(depart, ret_wd, strictly_after=True)
        else:
            return_date = _overnight_next_weekday(today, ret_wd, strictly_after=True)
            depart = return_date - timedelta(days=nights)
    elif m_return_rel:
        rel = today + timedelta(days=1 if m_return_rel.group(1) == 'พรุ่งนี้' else 2)
        return_date = rel if rel > depart else depart + timedelta(days=nights)
    else:
        return_date = depart + timedelta(days=nights)
    # กันวันที่ผ่านไปแล้ว/ช่วงยาวผิดปกติ — ประกาศที่ตีความแล้ววันไปอยู่ข้างหลัง
    # คืออ่านผิด ไม่เสนอร่างเลยดีกว่าเสนอร่างผิดให้บ้านกดยืนยันตาม
    if depart < today or return_date <= depart or (return_date - depart).days > 30:
        return None
    if (depart - today).days > 60:
        return None
    return {'person': person, 'kind': kind, 'depart': depart.isoformat(),
            'return': return_date.isoformat(),
            'nights': (return_date - depart).days,
            'return_part': return_part}


def format_overnight_draft(trip, sender_name):
    # ร่างทวนประกาศนอนค้าง โชว์วันไป-กลับเต็มและจังหวะเตือนที่นายเคาะไว้
    # เจ้าของโพสต์ตรวจก่อนยืนยันว่าใครไป วันไหน กลับวันไหน ใครโดนเตือนบ้าง
    person = trip.get('person') or sender_name
    depart = datetime.strptime(trip['depart'], '%Y-%m-%d')
    ret = datetime.strptime(trip['return'], '%Y-%m-%d')
    ret_label = THAI_WEEKDAYS[ret.weekday()] + (trip.get('return_part') or '')
    return (
        f"🧳 **เห็นประกาศไปนอนค้างของ{sender_name}ครับ — ทวนให้แบบนี้**\n"
        f"• {person}ไป{trip['kind']} {fmt_thai_date(depart)} นอนค้าง {trip['nights']} คืน "
        f"กลับ{ret_label} ({fmt_thai_date(ret)})\n"
        f"• เช้าวันก่อนไป สรุปกลุ่มจะบอกว่าพรุ่งนี้{person}ไม่อยู่\n"
        f"• เช้าวันไป เตือนส่วนตัว{person}ก่อนออกเดินทาง + สรุปกลุ่มบอกช่วงนี้{person}ไม่อยู่\n"
        f"• เช้าวันกลับ สรุปกลุ่มบอกวันนี้{person}กลับบ้าน\n"
        f'👉 เจ้าของประกาศพิมพ์ "ตกลง" = ลงปฏิทินตามนี้ / พิมพ์ "ไม่เอา" ถ้าไม่ลง\n'
        f"ไม่ตอบภายใน 10 นาที บอททิ้งร่างเงียบ ๆ ครับ")


def _confirm_overnight_trip(event, pend, user_id):
    # เจ้าของประกาศยืนยันแล้ว: สร้างอีเวนต์เดียวครอบช่วงไป-กลับ (เริ่ม 08:00
    # วันไป จบเที่ยงวันกลับ) แท็ก overnight-trip ให้สรุปเช้าเล่ารายวัน และ
    # overnight-personal ให้ตัวเตือน push ส่วนตัวคนเดินทางเช้าวันไปก่อน
    # ออกเดินทาง 30 นาที (07:30) — push เดียวของทั้งเรื่อง ไม่มี push กลุ่ม
    trip = pend['trip']
    sender_name = pend.get('sender_name') or 'ผู้ประกาศ'
    person = trip.get('person') or sender_name
    # กันลงซ้ำ: วันไปเดียวกันมีอีเวนต์นอนค้างของคนเดียวกันอยู่แล้ว = ไม่สร้างซ้ำ
    depart_day = datetime.strptime(trip['depart'], '%Y-%m-%d').date()
    for e in fetch_events_on_day(depart_day):
        info = overnight_trip_info(e.get('description', ''))
        if info and info['depart_date'] == depart_day and info['person'] == person:
            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text=f"🧳 ประกาศนอนค้างของ{person}ช่วงนี้มีในปฏิทินแล้วครับ ไม่ลงซ้ำให้ครับ"))
            return True
    # ปลายทาง push ส่วนตัว: คนเดินทางตาม env รายคนชุดเดียวกับประกาศตาราง
    # (ANNOUNCE_USER_ID_NUI ฯลฯ) ยังไม่ตั้ง env/ไม่รู้ชื่อ = เตือนคนโพสต์แทน
    # ไม่เดา userId เองเด็ดขาด
    target = _announce_person_uid(trip['person']) if trip.get('person') else None
    target = target or user_id
    tag = (f"[overnight-trip:person={person};kind={trip['kind']};depart={trip['depart']};"
           f"return={trip['return']};nights={trip['nights']};rpart={trip.get('return_part') or ''}] "
           f"[overnight-personal:{target}]")
    summary = f"{person}ไป{trip['kind']} นอนค้าง {trip['nights']} คืน"
    ok = add_to_calendar(summary, f"{trip['depart']}T08:00:00", [30],
                         description_extra=tag,
                         end_time_str=f"{trip['return']}T12:00:00")
    print(f"[r45-overnight] confirmed person={person} depart={trip['depart']} "
          f"return={trip['return']} created={bool(ok)}")
    if not ok:
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text="🧳 ลงปฏิทินไม่สำเร็จครับ ลองประกาศใหม่อีกครั้งนะครับ"))
        return True
    depart = datetime.strptime(trip['depart'], '%Y-%m-%d')
    ret = datetime.strptime(trip['return'], '%Y-%m-%d')
    ret_label = THAI_WEEKDAYS[ret.weekday()] + (trip.get('return_part') or '')
    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=(
            f"📅 **ลงปฏิทินครอบครัวแล้วครับ** {person}ไป{trip['kind']} "
            f"{fmt_thai_date(depart)} นอนค้าง {trip['nights']} คืน กลับ{ret_label} "
            f"({fmt_thai_date(ret)})\n"
            f"เช้าวันไปจะเตือนส่วนตัว{person}ก่อนออกเดินทาง ส่วนกลุ่มจะเห็นในสรุปเช้าครับ")))
    return True



def parse_single_outing_without_time(text, now=None):
    # รอบ 49: เคสจริงเย็น 26 ธ.ค. 2569 นายทวนประโยคอาหนุ่ยในกลุ่มว่า
    # "@เชฟเทียน @Snukie วันอังคาร 29 ธันวา ไปกินข้าวซอยบ้านม้งดอยปุยกันครับ"
    # แต่เวลาล้อหมุน 10.00 อยู่ข้อความก่อนหน้าของอากง ไม่ได้อยู่ในข้อความเดียวกัน
    # r48 จึงยังเงียบ รูปแคบนี้มีวันชัด + กิจกรรมออกบ้าน แต่ไม่มีเวลา ให้บอท
    # ถามเวลาล้อหมุนกลับแทนการเดาเวลาเอง
    lines = [ln.strip() for ln in clean_line_text_preserve_lines(text).splitlines() if ln.strip()]
    if not lines or 'ล้อหมุน' in text:
        return None
    today = (now or datetime.now(pytz.timezone('Asia/Bangkok'))).date()
    target, explicit = detect_announce_target_date(lines, today)
    if not explicit:
        return None
    activity = next((ln for ln in lines if any(k in ln for k in ('ไปกิน', 'กินข้าว', 'ไปเที่ยว', 'ไปทาน'))), None)
    if not activity:
        return None
    # ตัดแท็กชื่อคนและส่วนวันที่ออกจากชื่อกิจกรรมให้ร่างอ่านง่าย
    summary = re.sub(r'@\S+(?:\s+\*_\*)?', ' ', activity)
    summary = re.sub(r'วัน(?:จันทร์|อังคาร|พุธ|พฤหัสบดี|พฤหัส|ศุกร์|เสาร์|อาทิตย์)?\s*\d{1,2}\s*(?:ธันวา(?:คม)?|ธ\.ค\.)', ' ', summary)
    summary = ' '.join(summary.split()).strip(' -')
    if not summary:
        return None
    return {'target_date': target.isoformat(), 'summary': summary,
            'header_assignees': detect_announce_header_people(lines)}


def parse_departure_time_reply(text):
    # คำตอบเวลาล้อหมุนสั้น ๆ จากเจ้าของประกาศ เช่น 10 โมงเช้า / 10.00 / สิบโมงเช้า
    s = (text or '').strip()
    m = re.search(r'(\d{1,2})[:.](\d{2})', s)
    if m:
        hh, mm = int(m.group(1)), int(m.group(2))
        return (hh, mm) if hh <= 23 and mm <= 59 else None
    m = re.search(_NUM + r'\s*โมง(เช้า|เย็น)?(ครึ่ง)?', s)
    if m:
        n = _num_value(m.group(1))
        if not n or n > 12:
            return None
        hh = n + 12 if m.group(2) == 'เย็น' and n <= 6 else n
        return hh, 30 if m.group(3) else 0
    return None


def handle_announcement_flow(event, raw_text, now=None, merge_seconds=None):
    # คืน True = ข้อความนี้เป็นของโฟลว์ประกาศตาราง (จบที่นี่) / False = ไหลต่อปกติ
    source = event.source
    group_id = getattr(source, 'group_id', None) or getattr(source, 'room_id', None)
    if not group_id:
        return False  # ประกาศตารางเป็นเรื่องในกลุ่มเท่านั้น
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    user_id = source.user_id
    if merge_seconds is None:
        merge_seconds = ANNOUNCE_MERGE_SECONDS

    with ANNOUNCE_LOCK:
        pend = PENDING_ANNOUNCE.get(group_id)
        if pend and pend.get('expires') and now > pend['expires']:
            PENDING_ANNOUNCE.pop(group_id, None)  # ไม่ยืนยัน = ทิ้งเงียบ
            pend = None

    # ชั้นยืนยัน: เจ้าของโพสต์เท่านั้น คนอื่นพิมพ์อะไรก็ไม่แตะร่าง
    if pend and pend.get('stage') == 'confirm' and pend.get('owner') == user_id:
        # รอบ 45: ร่างประกาศนอนค้างใช้ช่องรอเดียวกัน จังหวะเตือนตายตัวตามที่
        # นายเคาะ (push ส่วนตัวเช้าวันไป + สรุปเช้ากลุ่ม) จึงไม่มีให้เลือกโหมด
        # ตกลง/ส่วนตัว/กลุ่ม แปลว่ายืนยันตามร่างทั้งหมด ไม่เอา = ทิ้งร่าง
        if pend.get('kind') == 'overnight':
            if is_reject_word(raw_text):
                with ANNOUNCE_LOCK:
                    PENDING_ANNOUNCE.pop(group_id, None)
                line_bot_api.reply_message(
                    event.reply_token,
                    TextSendMessage(text="รับทราบครับ ไม่ลงประกาศนอนค้างลงปฏิทิน"))
                return True
            sq_ov = _squeeze_for_match(raw_text or '')
            if (is_confirm_word(raw_text)
                    or _squeeze_for_match('ส่วนตัว') in sq_ov
                    or _squeeze_for_match('กลุ่ม') in sq_ov):
                with ANNOUNCE_LOCK:
                    PENDING_ANNOUNCE.pop(group_id, None)
                return _confirm_overnight_trip(event, pend, user_id)
            return False  # ข้อความอื่นระหว่างรอ — ร่างรอต่อ ไม่แย่งโฟลว์
        sq = _squeeze_for_match(raw_text or '')
        mode = None
        if is_reject_word(raw_text):
            with ANNOUNCE_LOCK:
                PENDING_ANNOUNCE.pop(group_id, None)
            line_bot_api.reply_message(event.reply_token,
                                       TextSendMessage(text="รับทราบครับ ไม่ลงรายการประกาศตารางลงปฏิทิน"))
            return True
        if _squeeze_for_match('ส่วนตัว') in sq:
            mode = 'personal'
        elif _squeeze_for_match('กลุ่ม') in sq:
            mode = 'group'
        elif is_confirm_word(raw_text):
            mode = 'personal'  # ไม่เลือกช่องเตือน = default ส่วนตัวคนแจ้ง
        if not mode:
            return False  # ข้อความอื่นของเจ้าของระหว่างรอ — ร่างรอต่อ ไม่แย่งโฟลว์
        with ANNOUNCE_LOCK:
            items = list(pend['items'])
            PENDING_ANNOUNCE.pop(group_id, None)
        # รอบ 43: สร้างลงวันเป้าหมายจากหัวข้อ (พรุ่งนี้ = วันพรุ่งนี้จริง
        # ไม่ใช่วันโพสต์) กันซ้ำเทียบอีเวนต์ของวันเป้าหมายรายวันเช่นกัน
        events_by_day = {}
        created, skipped = [], []
        for it in items:
            day = _announce_item_date(it)
            if day not in events_by_day:
                events_by_day[day] = fetch_events_on_day(day)
            if announcement_existing_match(it, events_by_day[day]):
                skipped.append(it)
                continue
            start_str = f"{day.isoformat()}T{it['hh']:02d}:{it['mm']:02d}:00"
            # โหมดส่วนตัว: เตือนคนโพสต์ + คนทำรายรายการ โหมดกลุ่ม: เตือนกลุ่ม
            # + คนทำส่วนตัวเสมอ (นายสั่งให้เตือนคนทำด้วยทั้งสองโหมด)
            targets = resolve_announce_targets(it, user_id)
            tag = f"[announce-personal:{','.join(targets)}]"
            if mode == 'group':
                tag += " [announce-group]"
            if add_to_calendar(it['summary'], start_str, [30], description_extra=tag):
                created.append(it)
            else:
                skipped.append(it)
        mode_text = ("เตือนส่วนตัวคนประกาศ+คนในหัวข้อ/คนทำก่อน 30 นาที" if mode == 'personal'
                     else "เตือนในกลุ่ม + คนทำส่วนตัวก่อน 30 นาที")
        lines = [f"📅 **ลงปฏิทินครอบครัวแล้ว {len(created)} รายการครับ** ({mode_text})"]
        for it in created:
            lines.append(f"• {_announce_date_label(_announce_item_date(it))} {it['hh']:02d}:{it['mm']:02d} น. {it['summary']}")
        for it in skipped:
            lines.append(f"• {_announce_date_label(_announce_item_date(it))} {it['hh']:02d}:{it['mm']:02d} น. {it['summary']} (ข้าม — มีอยู่แล้ว/ลงไม่สำเร็จ)")
        print(f"[r43-announce] confirmed mode={mode} created={len(created)} skipped={len(skipped)}")
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text="\n".join(lines)))
        return True

    # รอบ 49: รอเจ้าของประกาศตอบเวลาล้อหมุนของนัดออกบ้านเดี่ยว
    if pend and pend.get('kind') == 'outing_time' and pend.get('owner') == user_id:
        if is_reject_word(raw_text):
            with ANNOUNCE_LOCK:
                PENDING_ANNOUNCE.pop(group_id, None)
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text="รับทราบครับ ไม่ลงนัดนี้ลงปฏิทิน"))
            return True
        got = parse_departure_time_reply(raw_text)
        if not got:
            return False
        hh, mm = got
        item = {'hh': hh, 'mm': mm, 'summary': f"ล้อหมุนไป{pend['outing']['summary']}",
                'assignee': None, 'header_assignees': pend['outing'].get('header_assignees') or [],
                'target_date': pend['outing']['target_date'], 'date_explicit': True}
        sender_name = pend.get('sender_name') or 'ผู้ประกาศ'
        with ANNOUNCE_LOCK:
            PENDING_ANNOUNCE[group_id] = {
                'stage': 'confirm', 'owner': user_id, 'items': [item],
                'sender_name': sender_name,
                'expires': now + timedelta(minutes=ANNOUNCE_CONFIRM_MINUTES),
            }
        line_bot_api.reply_message(
            event.reply_token,
            TextSendMessage(text=format_announcement_draft([item], [], [], sender_name)))
        return True

    if not pend:
        outing = parse_single_outing_without_time(raw_text, now=now)
        if outing:
            sender_name = get_user_display_name(user_id, group_id)
            with ANNOUNCE_LOCK:
                PENDING_ANNOUNCE[group_id] = {
                    'stage': 'outing_time', 'kind': 'outing_time', 'owner': user_id,
                    'outing': outing, 'sender_name': sender_name,
                    'expires': now + timedelta(minutes=ANNOUNCE_CONFIRM_MINUTES),
                }
            day = _announce_item_date(outing)
            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text=f"เห็นนัด{_announce_date_label(day)} {outing['summary']}ครับ ล้อหมุนกี่โมงครับ? ตอบสั้น ๆ เช่น 10 โมงเช้า ได้เลยครับ"))
            return True

    # รอบ 45: ประกาศนอนค้างเป็นข้อความเดี่ยวจบในตัว ไม่ต้องรอรวมหลายข้อความ
    # แบบประกาศตาราง จึงทวนร่างทันทีด้วย reply token ของข้อความนั้นเลย
    # (ภาพกำหนดการที่ส่งแยกมา บอทไม่อ่าน — วันไป-กลับมาจากตัวข้อความล้วน)
    if not pend:
        trip = parse_overnight_announcement(raw_text, now=now)
        if trip:
            sender_name = get_user_display_name(user_id, group_id)
            with ANNOUNCE_LOCK:
                PENDING_ANNOUNCE[group_id] = {
                    'stage': 'confirm', 'kind': 'overnight', 'owner': user_id,
                    'trip': trip, 'sender_name': sender_name,
                    'expires': now + timedelta(minutes=ANNOUNCE_CONFIRM_MINUTES),
                }
            print(f"[r45-overnight] draft posted group={group_id} "
                  f"person={trip.get('person')} depart={trip['depart']} return={trip['return']}")
            line_bot_api.reply_message(
                event.reply_token,
                TextSendMessage(text=format_overnight_draft(trip, sender_name)))
            return True

    # ชั้นรอรวม: เจ้าของเดิมส่งรายการเพิ่มภายใน 15 วิ ให้รวมเข้าร่างเดียวกัน
    items = parse_announcement_items(raw_text, now=now)
    if pend and pend.get('stage') == 'collect' and pend.get('owner') == user_id and items:
        with ANNOUNCE_LOCK:
            have = {(i.get('target_date'), i['hh'], i['mm'], i['summary']) for i in pend['items']}
            for it in items:
                if (it.get('target_date'), it['hh'], it['mm'], it['summary']) not in have:
                    pend['items'].append(it)
            # รอบ 42: แผนชุดเดียวอาจแยกส่งสองข้อความ หัวข้ออยู่ข้อความแรก
            # รายการชุดหลังไม่มีหัวข้อ — รวมชื่อเจ้าของแผนจากทุกข้อความแล้ว
            # ผูกให้ทุกรายการในร่างเดียวกัน ไม่งั้นชุดหลังเตือนคนโพสต์อย่างเดียว
            merged_people = []
            for it in pend['items']:
                for n in it.get('header_assignees') or []:
                    if n not in merged_people:
                        merged_people.append(n)
            for it in pend['items']:
                it['header_assignees'] = list(merged_people)
            # รอบ 43: วันของแผนสืบทอดแบบเดียวกับชื่อเจ้าของแผน — หัวข้อ
            # "พรุ่งนี้" อยู่ข้อความแรก รายการชุดหลังไม่มีหัวข้อระบุวัน ต้อง
            # เลื่อนไปพรุ่งนี้ทั้งชุด ไม่ใช่ตกกลับเป็นวันนี้ครึ่งชุด
            explicit_days = [i['target_date'] for i in pend['items'] if i.get('date_explicit')]
            if explicit_days:
                for it in pend['items']:
                    if not it.get('date_explicit'):
                        it['target_date'] = explicit_days[0]
                        it['date_explicit'] = True
        print(f"[r43-announce] merged +{len(items)} items group={group_id}")
        return True

    if not items or pend:
        return False
    # ประกาศใหม่: เก็บร่าง + ตั้งเวลาทวนหลังรอรวม (reply token อายุ ~30 วิ
    # รอ 15 วิยังเหลือเวลาให้ reply ทัน) — merge_seconds=0 คือทวนทันที (เทสต์)
    with ANNOUNCE_LOCK:
        PENDING_ANNOUNCE[group_id] = {
            'stage': 'collect', 'owner': user_id, 'items': items,
            'reply_token': event.reply_token,
            'sender_name': get_user_display_name(user_id, group_id),
            'expires': now + timedelta(minutes=ANNOUNCE_CONFIRM_MINUTES),
        }
    print(f"[r43-announce] collect started group={group_id} items={len(items)} merge={merge_seconds}s")
    if merge_seconds and merge_seconds > 0:
        threading.Timer(merge_seconds, _post_announcement_draft, args=(group_id,)).start()
    else:
        _post_announcement_draft(group_id, now=now)
    return True


# ===== โหมดสรุปเที่ยวบินจากรูปแผนเดินทาง (เพิ่ม 22 ต.ค. 2569) =====
# แนวคิดเดียวกับโหมดสรุปนัด: AI ถอดข้อมูล เสนอร่าง คนในกลุ่มยืนยันก่อนลงปฏิทินเสมอ
# ขั้นตอน: ใครส่งรูปตั๋ว/แผนเดินทางเข้ากลุ่มไว้ก่อน → พิมพ์ทริกเกอร์ "สรุปเที่ยวบิน"
#         → บอทดึงรูปล่าสุดจาก log (ลิงก์ Cloudinary คอลัมน์ H) → Gemini ถอดเป็น JSON + ตรวจรูปแบบ
#         → โพสต์ร่างในกลุ่ม → ใครพิมพ์ "โอเค/เพิ่ม" ภายใน 10 นาที ถึงสร้างอีเวนต์เที่ยวบินจริง (ขาละ 1 อีเวนต์)
TRAVEL_TRIGGERS = ['สรุปเที่ยวบิน', 'สรุปการเดินทาง', 'สรุปแผนเดินทาง', 'สรุปตั๋ว', 'ถอดตั๋ว', 'ลงตารางเที่ยวบิน']
PENDING_TRAVEL = {'data': None, 'expires': None, 'group_id': None}
TRAVEL_REMINDERS = [1440, 180]  # เตือนล่วงหน้า 1 วัน + 3 ชั่วโมงก่อนออกเดินทาง

def find_latest_image_urls(limit=3):
    # หา URL รูปล่าสุดจากแท็บ log (คอลัมน์ H) เรียงจากใหม่สุด — ดูย้อนหลังหลายใบเผื่อรูปล่าสุดไม่ใช่เอกสารเดินทาง
    try:
        rows = get_sheet().get_all_values()
    except Exception as e:
        print(f"Find latest image error: {e}")
        return []
    urls = []
    for r in reversed(rows):
        if len(r) >= 8 and isinstance(r[7], str) and r[7].startswith('http'):
            urls.append(r[7])
            if len(urls) >= limit:
                break
    return urls

def download_image_bytes(url):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read()
    except Exception as e:
        print(f"Download image error: {e}")
        return None

def validate_itinerary(data):
    # ตรวจข้อมูลที่ AI ถอดมาก่อนเชื่อ: รูปแบบวันที่/เวลา + ช่วงวันที่สมเหตุสมผล + แปลงปี พ.ศ. ที่หลุดมา
    try:
        legs = data.get('legs') or []
        if not legs or len(legs) > 6:
            return None
        tz = pytz.timezone('Asia/Bangkok')
        today = datetime.now(tz).date()
        clean_legs = []
        for leg in legs:
            d = datetime.strptime(str(leg.get('date', '')), '%Y-%m-%d').date()
            if d.year > 2400:  # AI ส่งปี พ.ศ. หลุดมา → แปลงเป็น ค.ศ.
                d = d.replace(year=d.year - 543)
            datetime.strptime(str(leg.get('depart', '')), '%H:%M')
            datetime.strptime(str(leg.get('arrive', '')), '%H:%M')
            if not (leg.get('from_city') and leg.get('to_city')):
                return None
            if not (today - timedelta(days=1) <= d <= today + timedelta(days=370)):
                return None
            leg = dict(leg)
            leg['date'] = d.strftime('%Y-%m-%d')
            clean_legs.append(leg)
        passengers = [str(p).strip() for p in (data.get('passengers') or []) if str(p).strip()]
        return {
            'is_itinerary': True,
            'booking_ref': data.get('booking_ref') or None,
            'passengers': passengers[:6],
            'legs': clean_legs,
        }
    except Exception as e:
        print(f"Itinerary validate error: {e}")
        return None

def extract_itinerary_from_image(image_bytes):
    if not gemini_client or not image_bytes:
        return None
    prompt = """รูปนี้อาจเป็นเอกสารแผนการเดินทาง (ตั๋วเครื่องบิน/รถไฟ/รถทัวร์ หรือหน้ายืนยันการจองจาก Trip.com, Traveloka, สายการบิน ฯลฯ)

งานของคุณ: ถอดข้อมูลการเดินทางจากรูปให้ครบทุกเที่ยว (legs) เฉพาะที่เห็นในรูปจริง ๆ ห้ามเดาหรือแต่งเพิ่ม

กฎสำคัญ:
- ถ้ารูปไม่ใช่เอกสารการเดินทางเลย ให้ตอบ {"is_itinerary": false} เท่านั้น
- วันที่: ตอบเป็นปีคริสต์ศักราชรูปแบบ YYYY-MM-DD เสมอ — ถ้าในรูปเป็นปีพุทธศักราช (เช่น 2569) ให้ลบ 543 ก่อน (2569 → 2026)
- เวลา: รูปแบบ HH:MM (24 ชั่วโมง)
- ชื่อผู้โดยสาร: คัดลอกตามที่พิมพ์ในเอกสาร (ตัวพิมพ์ใหญ่ภาษาอังกฤษได้)
- ถ้าอ่านช่องไหนไม่ออก ให้ใส่ null แทนการเดา

ตอบเป็น JSON อย่างเดียวเท่านั้น รูปแบบ:
{"is_itinerary": true, "booking_ref": "เลขที่การจอง หรือ null", "passengers": ["ชื่อผู้โดยสาร"], "legs": [{"airline": "ชื่อสายการบิน/ผู้ให้บริการ หรือ null", "flight_no": "หมายเลขเที่ยวบิน/ขบวน หรือ null", "from_city": "เมืองต้นทาง", "from_airport": "สนามบิน/สถานีต้นทาง หรือ null", "to_city": "เมืองปลายทาง", "to_airport": "สนามบิน/สถานีปลายทาง หรือ null", "date": "YYYY-MM-DD", "depart": "HH:MM", "arrive": "HH:MM"}]}"""
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=[prompt, types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")],
            )
            raw = response.text.strip()
            if raw.startswith('```'):
                raw = raw.strip('`')
                if raw.lower().startswith('json'):
                    raw = raw[4:].strip()
            data = json.loads(raw)
            if not data.get('is_itinerary'):
                return {'is_itinerary': False}
            valid = validate_itinerary(data)
            if valid:
                return valid
            print(f"Itinerary attempt {attempt+1}: ถอดได้แต่ข้อมูลไม่ผ่านการตรวจ ลองใหม่")
            time.sleep(1)
        except Exception as e:
            print(f"Itinerary extract attempt {attempt+1} error: {e}")
            time.sleep(2)
    return None

def add_flight_events(data):
    # สร้างอีเวนต์ปฏิทินขาละ 1 อีเวนต์ คืนจำนวนที่สร้างสำเร็จ
    try:
        service = get_calendar_service()
    except Exception as e:
        print(f"Flight calendar service error: {e}")
        return 0
    tz = pytz.timezone('Asia/Bangkok')
    overrides = [{'method': 'popup', 'minutes': m} for m in TRAVEL_REMINDERS]
    created = 0
    for leg in data['legs']:
        try:
            start_dt = tz.localize(datetime.strptime(f"{leg['date']}T{leg['depart']}:00", '%Y-%m-%dT%H:%M:%S'))
            end_dt = tz.localize(datetime.strptime(f"{leg['date']}T{leg['arrive']}:00", '%Y-%m-%dT%H:%M:%S'))
            if end_dt <= start_dt:
                end_dt += timedelta(days=1)  # เที่ยวบินข้ามคืน: เวลาถึงเป็นของวันถัดไป
            code = (leg.get('flight_no') or '').strip()
            title = f"✈️ {code + ' ' if code else ''}{leg['from_city']} → {leg['to_city']}"
            desc = []
            route = leg['from_city']
            if leg.get('from_airport'):
                route += f" ({leg['from_airport']})"
            route += f" → {leg['to_city']}"
            if leg.get('to_airport'):
                route += f" ({leg['to_airport']})"
            desc.append(f"เส้นทาง: {route}")
            carrier = ' '.join(x for x in [(leg.get('airline') or '').strip(), code] if x)
            if carrier:
                desc.append(f"เที่ยวบิน: {carrier}")
            if data.get('passengers'):
                desc.append("ผู้โดยสาร: " + ", ".join(data['passengers']))
            if data.get('booking_ref'):
                desc.append(f"เลขที่การจอง: {data['booking_ref']}")
            desc.append("⏰ เผื่อเวลาเช็กอินเที่ยวบินในประเทศอย่างน้อย 1.5–2 ชั่วโมง")
            desc.append("(บอทถอดจากรูปแผนเดินทางในกลุ่ม และมีสมาชิกยืนยันก่อนลงปฏิทิน)")
            desc.append(remind_marker(TRAVEL_REMINDERS))
            event = {
                'summary': title,
                'description': "\n".join(desc),
                'start': {'dateTime': start_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
                'end': {'dateTime': end_dt.isoformat(), 'timeZone': 'Asia/Bangkok'},
                'reminders': {'useDefault': False, 'overrides': overrides},
            }
            if leg.get('from_airport'):
                event['location'] = leg['from_airport']
            result = service.events().insert(calendarId=FAMILY_CALENDAR_ID, body=event).execute()
            # ย้ำ reminder ด้วย patch (บทเรียนเดียวกับโหมดสรุปนัด: override ตอน insert บางครั้งไม่ติด)
            try:
                service.events().patch(
                    calendarId=FAMILY_CALENDAR_ID, eventId=result['id'],
                    body={'reminders': {'useDefault': False, 'overrides': overrides}},
                ).execute()
            except Exception as e:
                print(f"Flight reminder patch error: {e}")
            created += 1
        except Exception as e:
            print(f"Error adding flight event: {e}")
    return created

def format_travel_draft(data):
    tz = pytz.timezone('Asia/Bangkok')
    lines = ["✈️ **บอทถอดแผนเดินทางจากรูปให้แบบนี้ครับ**"]
    if data.get('passengers'):
        lines.append("👥 ผู้โดยสาร: " + ", ".join(data['passengers']))
    if data.get('booking_ref'):
        lines.append(f"🎫 เลขที่การจอง: {data['booking_ref']}")
    for i, leg in enumerate(data['legs'], 1):
        d = tz.localize(datetime.strptime(leg['date'], '%Y-%m-%d'))
        code = (leg.get('flight_no') or '').strip()
        lines.append(f"{i}) {code + ' ' if code else ''}{leg['from_city']} → {leg['to_city']}")
        lines.append(f"🗓 {fmt_thai_date(d)} เวลา {leg['depart']}–{leg['arrive']} น.")
    lines.append("🔔 เตือนล่วงหน้า 1 วัน และ 3 ชั่วโมงก่อนออกเดินทาง")
    lines.append('👉 พิมพ์ "โอเค" หรือ "เพิ่ม" ภายใน 10 นาทีเพื่อลงปฏิทิน — พิมพ์ "ยกเลิก" ถ้าไม่เอา')
    return "\n".join(lines)

def handle_travel_flow(event, msg_text):
    # คืนค่า True = จัดการข้อความนี้แล้ว (ส่ง reply แล้ว) — แต่ยังให้ไหลไปลง log ตามปกติ (แบบเดียวกับโหมดสรุปนัด)
    source = event.source
    group_id = getattr(source, 'group_id', None) or getattr(source, 'room_id', None) or getattr(source, 'user_id', None)
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    pending = PENDING_TRAVEL.get('data')
    if pending and PENDING_TRAVEL.get('expires'):
        if now > PENDING_TRAVEL['expires']:
            PENDING_TRAVEL['data'] = None
            pending = None
        elif PENDING_TRAVEL.get('group_id') == group_id:
            if is_reject_word(msg_text):
                PENDING_TRAVEL['data'] = None
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text="รับทราบครับ ไม่ลงแผนเดินทางนี้ลงปฏิทิน"))
                return True
            if is_confirm_word(msg_text):
                created = add_flight_events(pending)
                PENDING_TRAVEL['data'] = None
                if created:
                    first = pending['legs'][0]
                    d = tz.localize(datetime.strptime(first['date'], '%Y-%m-%d'))
                    text = (f"📅 **ลงปฏิทินครอบครัวแล้วครับ!**\n"
                            f"✈️ ทั้งหมด {created} เที่ยวบิน\n"
                            f"🗓 เที่ยวแรก: {fmt_thai_date(d)} เวลา {first['depart']} น.\n"
                            f"🔔 บอทจะเตือนในกลุ่มล่วงหน้า 1 วัน และ 3 ชั่วโมงก่อนบินครับ")
                else:
                    text = "❌ ลงปฏิทินไม่สำเร็จ ลองพิมพ์ 'สรุปเที่ยวบิน' ให้บอททำร่างใหม่นะครับ"
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=text))
                return True
            return False  # ข้อความอื่นระหว่างรอร่าง — ปล่อย flow ปกติ ร่างยังรอต่อ
    if any(t in msg_text for t in TRAVEL_TRIGGERS):
        found = None
        for url in find_latest_image_urls(3):
            image_bytes = download_image_bytes(url)
            if not image_bytes:
                continue
            result = extract_itinerary_from_image(image_bytes)
            if result and result.get('is_itinerary'):
                found = result
                break
        if not found:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(
                text="🔍 เราดูรูปล่าสุดในบันทึกแล้ว ยังไม่เจอแผนเดินทางที่ถอดได้ครับ — ส่งรูปตั๋ว/แผนเดินทางเข้ากลุ่มก่อน แล้วพิมพ์ 'สรุปเที่ยวบิน' อีกครั้งนะครับ"))
            return True
        PENDING_TRAVEL['data'] = found
        PENDING_TRAVEL['expires'] = now + timedelta(minutes=10)
        PENDING_TRAVEL['group_id'] = group_id
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text=format_travel_draft(found)))
        return True
    return False

# ===== โหมดใบนัดจากรูป (เพิ่ม 31 ต.ค. 2569 ข้อ 3) =====
# เคสจริง 30 ต.ค. 2569: อากงแคปหน้าจอแอป รพ. (นัด 12 พ.ย. 09:30 ห้องตรวจ 110) ลงกลุ่ม แต่วันนั้นบอทอ่านรูปได้
# แค่บรรยาย + ลงชีต นายต้องถอดข้อความพิมพ์ส่งบอทเอง — รอบนี้ให้บอทสกัดใบนัดจากรูปที่ส่งเข้ากลุ่มโดยตรง:
# รูปเข้า → AI ถอดเป็น JSON → โค้ด validation เข้ม (รูปแบบวันที่/เวลา + แปลง พ.ศ. + ช่วงวันที่) → เสนอ "ร่าง" ในกลุ่ม
# → คนพิมพ์ยืนยันก่อนเสมอ บอทไม่มีสิทธิ์ลงปฏิทินเองจากรูป (หลักเดียวกับโหมดสรุปนัด/เที่ยวบิน)
# รูปที่ไม่ผ่าน validation (รูปอาหาร/รูปทั่วไป) จะเงียบสนิท ไหลไป log ตามเดิม ไม่เสนอร่างกวนกลุ่ม
PENDING_APPT = {'data': None, 'expires': None, 'group_id': None}
APPT_TRIGGERS = ['ลงนัดจากรูป', 'สรุปใบนัด', 'อ่านใบนัด', 'ลงใบนัด', 'สรุปนัดจากรูป',
                 'ทำนัดจากรูป', 'ทำนัดหมายจากรูป', 'แกะนัดจากรูป', 'นัดหมายจากรูป', 'นัดจากรูป']
APPT_DEFAULT_TIME = '08:00'  # ใบนัด รพ. บางใบมีแค่วันไม่มีเวลา — บ้านนี้ออกบ้านไป รพ. กัน 7:00 ไม่เกิน 08:00
# จึงตั้ง 08:00 เป็นค่าตั้งต้น (นายอธิบาย 31 ต.ค.: นัด รพ. เน้น "แจ้งเตือนล่วงหน้า 1 วัน" มากกว่าเวลาเป๊ะ ๆ)
# และบอกในร่างชัด ๆ ว่าเป็นค่าตั้งต้น ไม่เงียบใส่เอง

def validate_appointment(data):
    # ตรวจข้อมูลที่ AI ถอดมาก่อนเชื่อ (แบบเดียวกับ validate_itinerary)
    try:
        if not data or not data.get('is_appointment'):
            return None
        tz = pytz.timezone('Asia/Bangkok')
        today = datetime.now(tz).date()
        d = datetime.strptime(str(data.get('date', '')), '%Y-%m-%d').date()
        if d.year > 2400:  # AI ส่งปี พ.ศ. หลุดมา → แปลงเป็น ค.ศ.
            d = d.replace(year=d.year - 543)
        if not (today - timedelta(days=1) <= d <= today + timedelta(days=370)):
            # กู้กรณี AI อ่านปี พ.ศ. แบบ 2 หลักในใบนัด ("12 พ.ย. 69") เป็น ค.ศ. 2069 (เคสเทสต์สด r7 31 ต.ค.:
            # ใบนัดอากงใบจริงโดนเงียบ เพราะวันที่หลุดออกนอกช่วงตรวจ) — เลข 2 หลัก "69" คือ พ.ศ. 2569 = ค.ศ. 2026
            # สูตรกู้: ปี ค.ศ. = (เลข 2 หลักท้าย) + 1957 จากนั้นเช็กช่วงอีกครั้ง ไม่เข้าช่วงก็ปฏิเสธตามเดิม
            d2 = None
            if 2000 <= d.year <= 2099:
                try:
                    d2 = d.replace(year=(d.year % 100) + 1957)
                except ValueError:
                    d2 = None
            if d2 and (today - timedelta(days=1) <= d2 <= today + timedelta(days=370)):
                d = d2
            else:
                return None
        raw_time = data.get('time')
        time_is_default = False
        if raw_time:
            datetime.strptime(str(raw_time), '%H:%M')
            t = str(raw_time)
        else:
            t = APPT_DEFAULT_TIME
            time_is_default = True
        patient = (str(data.get('patient_name') or '')).strip() or None
        dept = (str(data.get('department') or '')).strip() or None
        hospital = (str(data.get('hospital') or '')).strip() or None
        if not (patient or dept or hospital):
            return None
        title = (str(data.get('title') or '')).strip() or None
        if not title:
            title = dept or 'พบแพทย์ตามนัด'
        if patient and patient not in title and not title.startswith('พา'):
            # หัวข้อต้องบอกว่าเป็นนัดของใคร ไม่งั้นปฏิทินจะมีแต่นัดลอย ๆ ไม่รู้ของใคร
            # (ชื่อจะถูก normalize เป็นชื่อ canonical เช่น อากง ตอนแสดงร่าง/ลงปฏิทิน)
            title = f"พา{patient}ไป{title}"
        # รอบ 29 ข้อ C: เก็บ "ขั้นตอน" เป็นรายการมีโครงสร้าง — เคสจริง 27 พ.ย. 2569 สองใบ:
        # (1) ใบขั้นตอนวันนัด 4 ขั้นของนัดประสาท 8 ธ.ค. ถูกตีเป็นนัดแยกจนเนื้อหาหาย
        # (2) ใบ MRI มีช่องติ๊กขั้นตอนหลายข้อ ถูกยุบเป็นโน้ตก้อนเดียวคั่นด้วยคอมมา อ่านยาก
        # steps = รายการตามลำดับที่อ่านได้จากใบเท่านั้น (ช่องที่ติ๊ก/รายการเลขข้อ)
        # steps_title = หัวเรื่องของใบตามตัวอักษร (เช่น "ขั้นตอนวันนัด") ใช้เป็นหัวบล็อกตอนลงนัด
        raw_steps = data.get('steps')
        steps = []
        if isinstance(raw_steps, list):
            for s in raw_steps:
                if isinstance(s, str) and s.strip():
                    steps.append(s.strip())
        steps = steps[:12]  # เพดานกันโมเดลเทรายการยาวเกินจริง — ใบจริงของบ้านนี้ไม่เกิน ~6 ข้อ
        steps_title = (str(data.get('steps_title') or '')).strip() or None
        return {
            'is_appointment': True,
            'patient_name': patient,
            'title': title,
            'department': dept,
            'hospital': hospital,
            'date': d.strftime('%Y-%m-%d'),
            'time': t,
            'time_is_default': time_is_default,
            'note': (str(data.get('note') or '')).strip() or None,
            'steps': steps,
            'steps_title': steps_title,
        }
    except Exception as e:
        print(f"Appointment validate error: {e}")
        return None

def extract_appointment_from_image(image_bytes):
    if not gemini_client or not image_bytes:
        return None
    tz = pytz.timezone('Asia/Bangkok')
    today_str = datetime.now(tz).strftime('%Y-%m-%d')
    prompt = f"""รูปนี้อาจเป็น "ใบนัดหมายทางการแพทย์" เช่น ใบนัดโรงพยาบาล ภาพแคปหน้าจอแอปโรงพยาบาลที่มีนัดหมาย ใบนัดคลินิก/ทันตกรรม หรือบัตรนัด

งานของคุณ: ถอดข้อมูลนัดหมายจากรูปเฉพาะที่เห็นในรูปจริง ๆ ห้ามเดาหรือแต่งเพิ่ม

กฎสำคัญ:
- ถ้ารูปไม่ใช่ใบนัดหมายทางการแพทย์เลย ให้ตอบ {{"is_appointment": false}} เท่านั้น
- วันที่: ตอบเป็นปีคริสต์ศักราชรูปแบบ YYYY-MM-DD เสมอ — ถ้าในรูปเป็นปีพุทธศักราช (เช่น 2569) ให้ลบ 543 ก่อน (2569 → 2026) ถ้าระบุเป็นชื่อเดือนภาษาไทยหรือวันในสัปดาห์ ให้แปลงเป็นวันที่จริงโดยเทียบกับวันนี้ ({today_str})
- ปีในเอกสารไทยอาจเป็นเลข 2 หลัก เช่น "12 พ.ย. 69" หมายถึง พ.ศ. 2569 ให้ตอบ 2026-11-12 (ห้ามตอบปี 2069)
- รูปอาจเป็นภาพถ่ายจอมือถือหรือแคปหน้าจอที่มีแถบเมนู/ปุ่มของแอปปนอยู่ ให้สนใจเฉพาะเนื้อหาใบนัดในการ์ด/เอกสารในรูป
- เวลา: รูปแบบ HH:MM (24 ชั่วโมง) ถ้าในรูปไม่มีเวลา ให้ใส่ null ห้ามเดา
- ชื่อผู้ป่วย: คัดลอกตามที่พิมพ์ในเอกสาร
- ห้องตรวจ/เลขคิว/การเตรียมตัว/หมายเหตุอื่น: ใส่รวมใน note
- title: หัวข้อนัดสั้น ๆ ภาษาไทย เช่น "พบหมอเบาหวาน" หรือ "ตรวจ MRI"
- ขั้นตอน (steps): ถ้าในรูปมีรายการขั้นตอนเป็นข้อ ๆ — รายการเลขข้อในใบขั้นตอน/ใบคำแนะนำ หรือช่องติ๊ก (✓) บนใบนัดที่ระบุเส้นทางที่ผู้ป่วยต้องเดิน (เช่น ติดต่อจุดนั้น → ชำระเงิน → เจาะเลือด → ห้องตรวจ) — ให้ถอด "เฉพาะข้อที่ถูกติ๊ก/ถูกระบุให้ทำจริง" เรียงตามลำดับในใบ เป็นรายการข้อความใน steps และใส่หัวเรื่องของใบนั้นตามตัวอักษรใน steps_title (เช่น "ขั้นตอนวันนัด" หรือ "ขั้นตอนการเตรียมตัวตรวจคลื่นไฟฟ้าสมอง") ถ้าอ่านเครื่องหมายติ๊กไม่ชัดว่าข้อไหนถูกเลือก ห้ามเดาลำดับ/ห้ามแต่งข้อเพิ่ม ให้ใส่ steps เป็นรายการว่าง ขั้นตอนที่ไม่ได้ถูกติ๊กไม่ต้องใส่

ตอบเป็น JSON อย่างเดียวเท่านั้น รูปแบบ:
{{"is_appointment": true, "patient_name": "ชื่อผู้ป่วย หรือ null", "title": "หัวข้อสั้น ๆ หรือ null", "department": "แผนก/คลินิก หรือ null", "hospital": "ชื่อโรงพยาบาล/สถานพยาบาล หรือ null", "date": "YYYY-MM-DD หรือ null", "time": "HH:MM หรือ null", "note": "รายละเอียดอื่น หรือ null", "steps": ["ขั้นตอนที่ 1", "ขั้นตอนที่ 2"], "steps_title": "หัวเรื่องของใบขั้นตอน หรือ null"}}"""
    for attempt in range(3):
        try:
            response = gemini_client.models.generate_content(
                model=GEMINI_MODEL,
                contents=[prompt, types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")],
            )
            raw = response.text.strip()
            if raw.startswith('```'):
                raw = raw.strip('`')
                if raw.lower().startswith('json'):
                    raw = raw[4:].strip()
            data = json.loads(raw)
            if not data.get('is_appointment'):
                return {'is_appointment': False}
            valid = validate_appointment(data)
            if valid:
                return valid
            print(f"Appointment attempt {attempt+1}: ถอดได้แต่ข้อมูลไม่ผ่านการตรวจ ลองใหม่")
            time.sleep(1)
        except Exception as e:
            print(f"Appointment extract attempt {attempt+1} error: {e}")
            time.sleep(2)
    return None

def appt_same_day_warning(appt):
    # รอบ 30 ข้อ 3 (ฝั่งใบนัดรูป): ด่านกันซ้ำตัวเต็ม (find_suspected_duplicate) ผูกอยู่
    # กับโฟลว์พิมพ์สั่งเท่านั้น โฟลว์รูปไม่เคยผ่าน — เคส Bone Scan 1 ธ.ค. 2569 บอท
    # เสนอร่างซ้ำนัดทั้งวันที่มีอยู่แล้วโดยไม่มีคำเตือน นายต้องสังเกตเองแล้วพิมพ์ "ไม่เอา"
    # ตรงนี้จึงแค่ "เตือนในร่าง" ไม่เปลี่ยนโฟลว์ยืนยันเดิม: วันเดียวกันมีอีเวนต์ที่
    # น่าสงสัยว่าซ้ำ (สตริงร่วม ≥4 ตัวอักษร หรือนัด รพ. ทั้งคู่ — เกณฑ์เดียวกับข้อ (ง)
    # ใน find_suspected_duplicate ทั้งอีเวนต์ทั้งวันและแบบมีเวลา) ให้แนบบรรทัดเตือน
    # ท้ายร่าง คนตรวจร่างตัดสินใจเองด้วย ตกลง/ไม่เอา ตามเดิม
    # เช็กพัง = ไม่มีบรรทัดเตือน ห้ามทำร่างพังตาม (ร่างคือหัวใจของโฟลว์รูป)
    try:
        d = datetime.strptime(appt['date'], '%Y-%m-%d').date()
    except Exception:
        return None
    title = normalize_person_names(appt.get('title') or '')
    flat_new = title.replace(' ', '')
    pool = []
    try:
        pool += [{'summary': e['summary'], 'description': e.get('description', '')}
                 for e in fetch_allday_events_on_day(d)]
        pool += [{'summary': e['summary'], 'description': e.get('description', '')}
                 for e in fetch_events_on_day(d)]
    except Exception as e:
        print(f"Appt draft same-day warning failed: {e}")
        return None
    for e in pool:
        if any(x in e['summary'] for x in RESCHEDULE_EXCLUDE_SUMMARY):
            continue
        same_topic = _longest_common_substring_len(flat_new, e['summary'].replace(' ', '')) >= 4
        both_hospital = (is_hospital_appointment(title, appt.get('department') or '',
                                                  appt.get('hospital') or '')
                         and is_hospital_appointment(e['summary'], e['description']))
        if same_topic or both_hospital:
            return (f"⚠️ วันเดียวกันนี้มีนัด \"{e['summary']}\" อยู่ในปฏิทินแล้วครับ "
                    f"ถ้าเป็นนัดเดียวกัน พิมพ์ \"ไม่เอา\" ได้เลยครับ")
    return None

def format_appt_draft(appt):
    tz = pytz.timezone('Asia/Bangkok')
    d = tz.localize(datetime.strptime(appt['date'], '%Y-%m-%d'))
    lines = ["📋 **บอทเห็นใบนัดในรูปนี้ครับ** เสนอร่างนัดให้ตรวจก่อนลงปฏิทิน:"]
    lines.append(f"📌 หัวข้อ: {normalize_person_names(appt['title'])}")
    if appt.get('patient_name'):
        lines.append(f"👤 ผู้ป่วย: {appt['patient_name']}")
    if appt.get('department'):
        lines.append(f"🏥 แผนก: {appt['department']}")
    if appt.get('hospital'):
        lines.append(f"📍 สถานที่: {appt['hospital']}")
    lines.append(f"🗓 {fmt_thai_date(d)} เวลา {appt['time']} น.")
    if appt.get('time_is_default'):
        lines.append("⏰ ในรูปไม่ระบุเวลา บอทใส่ 08:00 น. ให้ก่อนนะครับ (เวลาเตรียมออกบ้านไป รพ. ปกติของบ้านเรา — สั่งแก้เวลาได้หลังลงปฏิทิน)")
    if appt.get('note'):
        lines.append(f"📝 {appt['note']}")
    # รอบ 29 ข้อ C: โชว์ขั้นตอนเป็นข้อเลขลำดับในร่างด้วย — เดิมขั้นตอนจากใบขั้นตอน/MRI
    # ปนอยู่ในโน้ตก้อนเดียว คนตรวจร่างมองไม่เห็นว่าต้องเดินขั้นตอนอะไรบ้างก่อนกด "ตกลง"
    if appt.get('steps'):
        lines.append(f"🧭 {appt.get('steps_title') or 'ขั้นตอน'}:")
        for i, s in enumerate(appt['steps'], 1):
            lines.append(f"{i}. {s}")
    # รอบ 30 ข้อ 3: แนบบรรทัดเตือนนัดซ้ำวันเดียวกัน (ถ้ามี) ก่อนบรรทัดสั่งยืนยัน —
    # คนตรวจร่างจะได้เห็นคำเตือนก่อนตัดสินใจกด "ตกลง" เสมอ
    _warn = appt_same_day_warning(appt)
    if _warn:
        lines.append(_warn)
    lines.append("พิมพ์ **'ตกลง'** เพื่อลงปฏิทินครอบครัว หรือ **'ไม่เอา'** เพื่อยกเลิก (ร่างรอ 10 นาทีครับ)")
    return "\n".join(lines)

def add_appt_to_calendar(appt):
    title = normalize_person_names(appt['title'])
    start_str = f"{appt['date']}T{appt['time']}:00"
    # ใบนัด = นัด รพ. เสมอ → เตือนล่วงหน้า 1 วัน (หัวใจของนัดแบบนี้) + 30 นาทีก่อนเวลาเจอหมอ
    link = add_to_calendar(title, start_str, [1440, 30])
    if not link:
        return None
    # เติมรายละเอียดจากใบนัดลง description ของอีเวนต์ (แทรกก่อน [remind:] ตามกฎเหล็กเรื่อง marker)
    details = []
    if appt.get('patient_name'):
        details.append(f"ผู้ป่วย: {appt['patient_name']}")
    if appt.get('department'):
        details.append(f"แผนก: {appt['department']}")
    if appt.get('hospital'):
        details.append(f"สถานที่: {appt['hospital']}")
    if appt.get('note'):
        details.append(f"หมายเหตุ: {appt['note']}")
    # รอบ 29 ข้อ C: ลงบล็อกขั้นตอนเป็นข้อเลขลำดับใต้หัวเรื่องของใบ — คนเปิดดูนัดใน
    # ปฏิทิน (และตัวเตือนของข้อ E/F) จะเห็นเส้นทางที่ต้องเดินวันนัดทันที ไม่ต้องขุดโน้ต
    if appt.get('steps'):
        block = [f"{appt.get('steps_title') or 'ขั้นตอน'}:"]
        block += [f"{i}. {s}" for i, s in enumerate(appt['steps'], 1)]
        details.append("\n".join(block))
    if appt.get('time_is_default'):
        details.append("เวลาในใบนัดไม่ระบุ — บอทตั้ง 08:00 น. ให้ก่อน")
    details.append("(นัดนี้บอทถอดจากรูปใบนัด และมีสมาชิกยืนยันก่อนลงปฏิทิน)")
    if LAST_EVENT.get('event_id'):
        try:
            service = get_calendar_service()
            ev = service.events().get(calendarId=FAMILY_CALENDAR_ID, eventId=LAST_EVENT['event_id']).execute()
            desc = ev.get('description', '') or ''
            new_desc = insert_before_remind_marker(desc, "\n".join(details))
            service.events().patch(
                calendarId=FAMILY_CALENDAR_ID,
                eventId=LAST_EVENT['event_id'],
                body={'description': new_desc},
            ).execute()
        except Exception as e:
            print(f"Appointment details patch error: {e}")
    # รอบ 29 ข้อ E: นัดจากใบนัดทุกเส้นทาง (ร่างยืนยัน "ตกลง" + โฟลว์ถามเวลา) ผ่าน
    # ฟังก์ชันนี้จุดเดียว — ตรวจกฎยืนพื้นตรงนี้ที่เดียวครอบหมด บรรทัดแจ้งงานล่วงหน้า
    # ฝากไว้ที่ LAST_ERRAND_NOTE ให้ผู้เรียกแนบท้ายข้อความยืนยันของตัวเอง
    errand_note = apply_advance_errand_rules(
        title, start_str, f"{appt.get('hospital') or ''} {appt.get('department') or ''}")
    if errand_note:
        LAST_ERRAND_NOTE['text'] = errand_note
    return link

# ===== รอบ 29 ข้อ D: แก้ร่างใบนัดที่รออยู่ด้วยข้อความ =====
# เคสจริง 27 พ.ย. 2569 (นัด EEG 19 มี.ค.): บอทอ่านลายมือชื่อผู้ป่วยผิดเป็น
# "ชลิไท ทั่วทอง" (ชื่อจริง "ธงไท ตั้งทอง") นายพิมพ์แก้ว่า "ผู้ป่วย ธงไท ตั้งทอง"
# ขณะร่างรออยู่ — บอทไม่รู้จักคำสั่งแก้ ร่างไม่เปลี่ยน แล้ว "ตกลง" ก็ยืนยันชื่อผิด
# ลงปฏิทินไปเลย (ต้องไปแก้ชื่อในอีเวนต์จริงทีหลัง) กฎ: ระหว่างร่างรอ ข้อความที่ไม่ใช่
# ตกลง/ไม่เอา แต่ขึ้นต้นด้วยป้ายฟิลด์ (ผู้ป่วย/ชื่อ/เวลา/วันที่/สถานที่/แผนก/หัวข้อ)
# หรือคำว่า "แก้" = คำสั่งแก้ร่างนั้นจุดเดียว แล้วโชว์ร่างที่แก้แล้วให้ตรวจซ้ำ
# ข้อความอื่นที่ไม่เข้าลายนี้ = ไม่ใช่คำสั่งแก้ ปล่อยโฟลว์ปกติ ห้ามกลืนแชต

APPT_EDIT_LABELS = [
    ('ผู้ป่วย', 'patient_name'), ('ชื่อ', 'patient_name'),
    ('เวลา', 'time'), ('วันที่', 'date'),
    ('สถานที่', 'hospital'), ('โรงพยาบาล', 'hospital'),
    ('แผนก', 'department'), ('คลินิก', 'department'),
    ('หัวข้อ', 'title'),
]

def parse_appt_draft_edit(text, now=None):
    # แกะคำสั่งแก้ร่าง → คืน (field, value) หรือ None เมื่อไม่ใช่ลายคำสั่งแก้
    # เวลา/วันที่แปลงเป็นค่ามาตรฐานทันที (HH:MM / YYYY-MM-DD) แปลงไม่ผ่าน = None
    # (ถือว่าไม่ใช่คำสั่งแก้ เช่น คนพิมพ์คุยว่า "เวลาไหนดี" จะได้ไม่โดนแย่ง)
    t = (text or '').strip()
    if not t:
        return None
    if t.startswith('แก้'):
        t = t[3:].lstrip(' :：')
    field = value = None
    for label, f in APPT_EDIT_LABELS:
        if t.startswith(label):
            rest = t[len(label):].lstrip(' :：').strip()
            if rest:
                field, value = f, rest
                break
    if not field:
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    if field == 'time':
        got = parse_reschedule_target_time(value) or parse_bare_time_answer(value)
        if not got:
            return None
        return 'time', f"{got[0]:02d}:{got[1]:02d}"
    if field == 'date':
        d = parse_full_appt_answer(value, now)[0]
        if not d:
            d_obj = parse_reschedule_target_date(value, now)
            d = d_obj.strftime('%Y-%m-%d') if d_obj else None
        if not d:
            return None
        return 'date', d
    return field, value

def apply_appt_draft_edit(appt, field, value):
    # ใช้คำสั่งแก้กับร่าง: แก้ผู้ป่วยต้องสร้างหัวข้อ "พา<ชื่อ>ไป..." ใหม่แบบเดียวกับ
    # ตอน validate ใบนัด (หัวข้อฝังชื่อเก่าไว้ ไม่งั้นปฏิทินยังโชว์ชื่อผิดอยู่ดี)
    appt = dict(appt)
    if field == 'patient_name':
        old = (appt.get('patient_name') or '').strip()
        appt['patient_name'] = value
        title = appt.get('title') or ''
        if old and old in title:
            title = title.replace(old, value)
        elif title.startswith('พา'):
            rest = title[2:]
            idx = rest.find('ไป')
            title = f"พา{value}ไป{rest[idx + 2:]}" if idx >= 0 else f"พา{value}ไป{rest}"
        elif value not in title:
            title = f"พา{value}ไป{title}"
        appt['title'] = title
    elif field == 'time':
        appt['time'] = value
        appt['time_is_default'] = False
    else:
        appt[field] = value
    return appt

def handle_appt_flow(event, msg_text):
    # คืนค่า True = จัดการข้อความนี้แล้ว (โฟลว์เดียวกับ handle_travel_flow)
    source = event.source
    group_id = getattr(source, 'group_id', None) or getattr(source, 'room_id', None) or getattr(source, 'user_id', None)
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    pending = PENDING_APPT.get('data')
    if pending and PENDING_APPT.get('expires'):
        if now > PENDING_APPT['expires']:
            PENDING_APPT['data'] = None
            pending = None
        elif PENDING_APPT.get('group_id') == group_id:
            if is_reject_word(msg_text):
                PENDING_APPT['data'] = None
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text="รับทราบครับ ไม่ลงใบนัดนี้ลงปฏิทิน"))
                return True
            if is_confirm_word(msg_text):
                link = add_appt_to_calendar(pending)
                PENDING_APPT['data'] = None
                if link:
                    LAST_EVENT['scope'] = qa_scope(event)
                    remember_departure_question(normalize_person_names(pending['title']), qa_scope(event))
                    d = tz.localize(datetime.strptime(pending['date'], '%Y-%m-%d'))
                    text = (f"📅 **ลงปฏิทินครอบครัวแล้วครับ!**\n"
                            f"📌 {normalize_person_names(pending['title'])}\n"
                            f"🗓 {fmt_thai_date(d)} เวลา {pending['time']} น.\n"
                            f"🔔 แจ้งเตือนล่วงหน้า 1 วัน และ 30 นาทีครับ\n"
                            f"{DEPARTURE_QUESTION}")
                    # รอบ 29 ข้อ E: แนบบรรทัดงานล่วงหน้า (ใบส่งตัว) ที่ add_appt_to_calendar
                    # ฝากไว้ตอนสร้างนัด ต่อท้ายข้อความยืนยัน
                    if LAST_ERRAND_NOTE.get('text'):
                        text += f"\n{LAST_ERRAND_NOTE['text']}"
                        LAST_ERRAND_NOTE['text'] = None
                else:
                    text = "❌ ลงปฏิทินไม่สำเร็จ ลองพิมพ์ 'ลงนัดจากรูป' ให้บอททำร่างใหม่นะครับ"
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=text))
                return True
            # รอบ 29 ข้อ D: ข้อความลาย "แก้ร่าง" (เช่น "ผู้ป่วย ธงไท ตั้งทอง" จากเคส
            # EEG ชื่อผิด) ให้แก้ร่างจุดนั้น ต่ออายุร่าง แล้วโชว์ร่างที่แก้แล้วซ้ำ —
            # ไม่เข้าลาย = ปล่อย flow ปกติตามเดิม ร่างยังรอต่อ (ห้ามกลืนข้อความคุยเล่น)
            edit = parse_appt_draft_edit(msg_text, now)
            if edit:
                PENDING_APPT['data'] = apply_appt_draft_edit(pending, edit[0], edit[1])
                PENDING_APPT['expires'] = now + timedelta(minutes=10)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(
                    text="✏️ แก้ร่างให้แล้วครับ ตรวจอีกครั้งก่อนยืนยัน:\n"
                         + format_appt_draft(PENDING_APPT['data'])))
                return True
            return False  # ข้อความอื่นระหว่างรอร่าง — ปล่อย flow ปกติ ร่างยังรอต่อ
    if any(t in msg_text for t in APPT_TRIGGERS):
        found = None
        for url in find_latest_image_urls(3):
            image_bytes = download_image_bytes(url)
            if not image_bytes:
                continue
            result = extract_appointment_from_image(image_bytes)
            if result and result.get('is_appointment'):
                found = result
                break
        if not found:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(
                text="🔍 เราดูรูปล่าสุดในบันทึกแล้ว ยังไม่เจอใบนัดที่ถอดได้ครับ — ส่งรูปใบนัดเข้ากลุ่มก่อน แล้วพิมพ์ 'ลงนัดจากรูป' อีกครั้งนะครับ"))
            return True
        PENDING_APPT['data'] = found
        PENDING_APPT['expires'] = now + timedelta(minutes=10)
        PENDING_APPT['group_id'] = group_id
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text=format_appt_draft(found)))
        return True
    return False

# ===== รอบ 29 ข้อ E: กฎยืนพื้นของบ้าน + งานล่วงหน้า + เช็กลิสต์หลังยืนยันนัด =====
# เคสจริง 27 พ.ย. 2569 (เคสใบส่งตัว): นัด รพ.มหาราชนครเชียงใหม่ของอานุก "ทุกนัด"
# ต้องไปขอใบส่งตัวจาก รพ.ตามสิทธิ์บัตรทองของเขาก่อน ล่วงหน้าอย่างน้อย 7 วัน และนัด
# ที่ติดกัน (8 + 9 ธ.ค.) ขอครั้งเดียวครอบคลุมทั้งคู่ — เงื่อนไขพวกนี้เป็น "ความรู้
# ประจำบ้าน" ที่ไม่เคยไปถึงบอท (บอทรู้แค่นัด) วันเทสต์สดเลยต้องลงอีเวนต์ขอใบส่งตัว
# ให้เองกับมือ 2 อัน ทางออก: สอนกฎครั้งเดียวเก็บลง bot_state (key 'family_rules')
# ครอบครัวแก้/เพิ่มกฎได้โดยไม่ต้อง deploy ใหม่ แล้วบอทสร้าง "งานล่วงหน้า" ให้เอง
# ทุกครั้งที่ลงนัดที่เข้ากฎ ส่วนเงื่อนไขเฉพาะนัด (เช่น "ถ้าเช้าเสร็จเร็ว ไปต่อนัดบ่าย
# ได้เลย ไม่ต้องรอ 13:00") ใช้เช็กลิสต์ถามสั้น ๆ หลังยืนยันนัดแทนการเดา

FAMILY_RULES_KEY = 'family_rules'
CHECKLIST_KEY_PREFIX = 'appt_checklist:'
CHECKLIST_TTL_MINUTES = 30
CHECKLIST_QUESTIONS = [
    "อีกนิดครับ นัดนี้มีขั้นตอนหรือการเตรียมตัวพิเศษไหมครับ (เช่น ต้องไปหลายจุด/งดน้ำงดอาหาร) — ถ้าไม่มี พิมพ์ \"ไม่มี\" ได้เลยครับ",
    "แล้วมีเงื่อนไขผูกกับนัดอื่น หรือต้องทำอะไรล่วงหน้าไหมครับ — ถ้าไม่มี พิมพ์ \"ไม่มี\" ได้เลยครับ",
]
CHECKLIST_NONE_WORDS = ['ไม่มี', 'ไม่ต้อง', 'ไม่มีครับ', 'ไม่มีค่ะ', 'ไม่มีอะไร', 'จบ', 'พอแล้ว']
# ช่องทางส่ง "บรรทัดงานล่วงหน้า" จาก add_appt_to_calendar (ซึ่งไม่รู้จัก event/ข้อความ
# ตอบกลับของผู้เรียก) กลับไปให้ผู้เรียกแนบท้ายข้อความยืนยันของตัวเอง — ใช้ครั้งเดียวแล้วล้าง
LAST_ERRAND_NOTE = {'text': None}

def load_family_rules():
    # อ่านกฎยืนพื้นจาก bot_state — ค่าที่บ้านตั้งไว้โค้ดไม่แตะ ยกเว้น "การถอดกฎที่
    # บ้านยกเลิกเอง" แบบจับคู่เป๊ะ ๆ ในรอบ 30 ข้อ 2 (กฎขอใบส่งตัว): กฎที่ถูกยกเลิก
    # ไปแล้วยังทำงานต่อเงียบ ๆ คือความเสียหายจริง เพราะบอทจะสร้างงานผิดให้บ้านทำ
    ok, raw = read_state_value(FAMILY_RULES_KEY)
    if ok and raw:
        try:
            rules = json.loads(raw)
            if isinstance(rules, list):
                # รอบ 30 ข้อ 2 (เคส 1 ธ.ค. 2569): กฎขอใบส่งตัวถูก "ยกเลิกโดยบ้านเอง"
                # — น้องนกยืนยันว่าเคสอานุกไม่ต้องขอใบส่งตัวเลยสำหรับนัดรักษาต่อเนื่อง
                # ที่ รพ.มหาราชนครเชียงใหม่ (แนว Cancer Anywhere) นายยกเลิกอีเวนต์
                # ขอใบส่งตัวในปฏิทินและแก้กฎในความจำหลักแล้ว แต่กฎที่ seed ไว้ใน
                # bot_state ตั้งแต่รอบ 29 ยังอยู่ — ไม่ถอดออกตรงนี้ บอทจะสร้างงานที่
                # บ้านไม่ต้องทำอีกทุกครั้งที่ลงนัดมหาราชของอานุก จับคู่แคบ ๆ เฉพาะ
                # กฎเดิมเป๊ะ ๆ (ชนิดงาน + ชื่องาน + ผู้ป่วย) กฎอื่นที่บ้านตั้งเอง
                # ไม่แตะ และเขียนค่ากลับเฉพาะเมื่อมีการถอดจริงเท่านั้น
                kept = [r for r in rules if not (
                    isinstance(r, dict)
                    and r.get('type') == 'advance_errand'
                    and r.get('errand_title') == 'ขอใบส่งตัว'
                    and r.get('patient_kw') == 'ธงไท')]
                if len(kept) != len(rules):
                    print("Family rules: ถอดกฎขอใบส่งตัวเดิมออก ตามการเปลี่ยนกฎของบ้าน 1 ธ.ค. 2569")
                    write_state_value(FAMILY_RULES_KEY, json.dumps(kept, ensure_ascii=False))
                return kept
        except Exception:
            pass
        return []
    # ยังไม่มี key นี้ใน state เลย: รอบ 29 เคย seed กฎขอใบส่งตัวเป็นค่าเริ่มต้น —
    # รอบ 30 ไม่ seed กฎอะไรอีก (กฎใบส่งตัวยกเลิกแล้วตามเคสข้างบน) เริ่มจากรายการ
    # ว่าง บ้านอยากเพิ่มกฎยืนพื้นใหม่ให้แก้ในชีต bot_state เองหรือบอก Muse
    write_state_value(FAMILY_RULES_KEY, json.dumps([], ensure_ascii=False))
    return []

def apply_advance_errand_rules(summary, start_iso, extra_text=''):
    # ตรวจกฎ advance_errand กับนัดที่เพิ่งสร้าง: เข้ากฎ → สร้างอีเวนต์งานล่วงหน้า
    # (วันนัด − days_before เวลา 09:00, เตือน [1440, 30]) ให้อัตโนมัติ เว้นแต่มีงาน
    # ชนิดเดียวกันอยู่ในหน้าต่างจัดกลุ่มแล้วและงานนั้น "เร็วพอ" สำหรับนัดนี้ด้วย
    # (งานที่ใช้ร่วมกันต้องล่วงหน้า ≥ days_before ของนัดที่เร็วที่สุดเสมอ — ถ้างานเดิม
    # ช้ากว่าที่นัดนี้ต้องการ ให้สร้างตัวใหม่ที่วันที่ถูกต้องแทน) คืนบรรทัดแจ้งสั้น ๆ
    # สำหรับแนบท้ายข้อความยืนยัน หรือ None เมื่อไม่เข้ากฎ/สร้างไม่ได้
    # หมายเหตุ: การสร้างงานเรียก add_to_calendar ซึ่งเขียนทับ LAST_EVENT — ต้อง
    # save/restore รอบการสร้าง ไม่งั้นโค้ดปลายทาง (จดเวลาออกบ้าน ฯลฯ) จะชี้ไปงานผิดตัว
    try:
        appt_dt = datetime.fromisoformat(start_iso)
    except Exception:
        return None
    haystack = f"{summary or ''} {extra_text or ''}"
    tz = pytz.timezone('Asia/Bangkok')
    for rule in load_family_rules():
        if rule.get('type') != 'advance_errand':
            continue
        patient_kw = rule.get('patient_kw') or ''
        place_kw = rule.get('place_kw') or ''
        if patient_kw and patient_kw not in haystack:
            continue
        if place_kw and place_kw not in haystack:
            continue
        try:
            days_before = int(rule.get('days_before') or 7)
            group_days = int(rule.get('group_adjacent_days') or 1)
        except Exception:
            days_before, group_days = 7, 1
        errand_title_word = rule.get('errand_title') or 'ขอใบส่งตัว'
        errand_date = (appt_dt - timedelta(days=days_before)).date()
        # ค้นงานชนิดเดียวกันในหน้าต่างจัดกลุ่ม (วันงาน ± group_days) จากปฏิทินจริง
        win_start = errand_date - timedelta(days=group_days)
        win_end = errand_date + timedelta(days=group_days)
        today = datetime.now(tz).date()
        found_dates = []
        try:
            hits = search_calendar_events(
                errand_title_word,
                days_back=max(0, (today - win_start).days + 1),
                days_ahead=max(0, (win_end - today).days + 1))
            for h in hits or []:
                try:
                    hd = datetime.strptime((h.get('start') or '')[:10], '%Y-%m-%d').date()
                except Exception:
                    continue
                if win_start <= hd <= win_end:
                    found_dates.append(hd)
        except Exception as e:
            print(f"Advance errand search error: {e}")
        usable = [d for d in found_dates if d <= errand_date]
        if usable:
            used = min(usable)
            d_th = tz.localize(datetime(used.year, used.month, used.day))
            return (f"📌 งานล่วงหน้า: มีนัด \"{errand_title_word}\" วันที่ {fmt_thai_date(d_th)} "
                    f"ครอบคลุมนัดนี้อยู่แล้วครับ ไม่ต้องขอซ้ำ")
        patient_disp = patient_kw or 'ผู้ป่วย'
        title = f"ไป{errand_title_word}ให้{patient_disp} (นัด {appt_dt.day} {THAI_MONTHS[appt_dt.month]} {appt_dt.year + 543})"
        saved_event = dict(LAST_EVENT)
        link = add_to_calendar(title, f"{errand_date.isoformat()}T09:00:00", [1440, 30])
        LAST_EVENT.clear()
        LAST_EVENT.update(saved_event)
        if not link:
            return None
        d_th = tz.localize(datetime(errand_date.year, errand_date.month, errand_date.day))
        return (f"📌 บอทสร้างงานล่วงหน้าให้แล้วครับ: \"ไป{errand_title_word}\" "
                f"{fmt_thai_date(d_th)} เวลา 09:00 น. (ล่วงหน้า {days_before} วันตามกฎของบ้าน)")
    return None

def append_event_detail_line(event_id, line):
    # ต่อข้อความเข้าท้าย description ของอีเวนต์ ใต้หัวข้อ "รายละเอียดเพิ่มเติม:"
    # (สร้างหัวข้อให้ถ้ายังไม่มี) — ใช้เก็บคำตอบเช็กลิสต์ข้อ E เช่น เงื่อนไขผูกนัดอื่น
    # แทรกก่อน [remind:] เสมอตามกฎเหล็กเรื่อง marker
    if not event_id or not line:
        return False
    try:
        service = get_calendar_service()
        ev = service.events().get(calendarId=FAMILY_CALENDAR_ID, eventId=event_id).execute()
        desc = ev.get('description', '') or ''
        addition = line if 'รายละเอียดเพิ่มเติม:' in desc else f"รายละเอียดเพิ่มเติม:\n{line}"
        service.events().patch(
            calendarId=FAMILY_CALENDAR_ID, eventId=event_id,
            body={'description': insert_before_remind_marker(desc, addition)},
        ).execute()
        return True
    except Exception as e:
        print(f"Checklist detail append error: {e}")
        return False

def _save_checklist(scope, event_id, step):
    tz = pytz.timezone('Asia/Bangkok')
    state = {'step': step, 'event_id': event_id,
             'expires': (datetime.now(tz) + timedelta(minutes=CHECKLIST_TTL_MINUTES)).isoformat()}
    return write_state_value(CHECKLIST_KEY_PREFIX + scope,
                             json.dumps(state, ensure_ascii=False))

def _load_checklist(scope, now):
    key = CHECKLIST_KEY_PREFIX + scope
    ok, raw = read_state_value(key)
    if not ok or not raw:
        return None
    try:
        state = json.loads(raw)
        expires = datetime.fromisoformat(state['expires']).astimezone(
            pytz.timezone('Asia/Bangkok'))
    except Exception:
        return None
    if now > expires:
        write_state_value(key, '')  # หมดอายุเงียบ ๆ ตามแบบสถานะค้างอื่นของบอท
        return None
    return key, state

def _start_appt_checklist(scope, event_id, base_text):
    # เริ่มเช็กลิสต์: แนบคำถามข้อ 1 ท้ายข้อความยืนยัน/ข้อความปิดโฟลว์ออกบ้าน
    # เริ่มไม่ได้ (ไม่มี event_id/เขียน state ไม่ผ่าน) = คืนข้อความเดิมเงียบ ๆ
    if not scope or not event_id:
        return base_text
    if _save_checklist(scope, event_id, 1):
        return base_text + f"\n❓ {CHECKLIST_QUESTIONS[0]}"
    return base_text

def handle_appt_checklist_answer(event, msg_text):
    # ตัวจัดการคำตอบเช็กลิสต์ (เรียกที่ขั้น 0.96 ก่อนคำถามออกบ้าน 0.97 — เช็กลิสต์
    # เริ่มหลังคำถามออกบ้านจบเท่านั้นตามลำดับ เลยไม่มีวันแย่งคำตอบกัน)
    # ด่านกันแย่ง: ข้อความที่หน้าตาเป็นทริกเกอร์ของโฟลว์อื่น (ตกลง/ไม่เอา/คำถามตาราง/
    # เลื่อนนัด/สร้างนัด/เวลาล้วน) ให้คืน None ปล่อยโฟลว์ปกติตัดสิน — สงสัยให้ปล่อย
    # เพราะเช็กลิสต์หมดอายุเองใน 30 นาทีอยู่แล้ว ไม่จำเป็นต้องแย่งทุกข้อความ
    scope = qa_scope(event)
    if not scope:
        return None
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    loaded = _load_checklist(scope, now)
    if not loaded:
        return None
    key, state = loaded
    t = (msg_text or '').strip()
    if not t:
        return None
    if (is_confirm_word(t) or is_reject_word(t) or is_schedule_question(t)
            or any(w in t for w in RESCHEDULE_WORDS) or any(w in t for w in APPT_TRIGGERS)
            or parse_departure_time(t) or parse_bare_time_answer(t)):
        return None
    step = state.get('step') or 1
    event_id = state.get('event_id')
    is_none_answer = (len(t) <= 30 and 'แต่' not in t
                      and any(w in t for w in CHECKLIST_NONE_WORDS))
    if is_none_answer:
        if step == 1 and _save_checklist(scope, event_id, 2):
            return f"❓ {CHECKLIST_QUESTIONS[1]}"
        write_state_value(key, '')
        return "รับทราบครับ จบเรื่องนัดนี้แล้วครับ 🙏"
    append_event_detail_line(event_id, t)
    if step == 1 and _save_checklist(scope, event_id, 2):
        return ("✏️ จดไว้ในนัดให้แล้วครับ (ใต้หัวข้อ \"รายละเอียดเพิ่มเติม\")\n"
                f"❓ {CHECKLIST_QUESTIONS[1]}")
    write_state_value(key, '')
    return "✏️ จดไว้ในนัดให้แล้วครับ ขอบคุณครับ 🙏"

def event_detail_lines(description):
    # รอบ 29 ข้อ E(4): ดึง "รายละเอียดที่คนต้องรู้ก่อนออกบ้าน" จาก description มาโชว์
    # ในตัวเตือน push และบรรทัดนัดของสรุปเช้า — เคสใบส่งตัว/EEG: เวลาออกบ้าน ขั้นตอน
    # และเงื่อนไขพิเศษเคยจมอยู่ใน description จนไม่มีใครเห็นตอนเตือนดัง
    # คืน list สั้น ๆ: บรรทัด 🚗 ออกบ้าน (ถ้ามี) + บรรทัดแรกของบล็อกขั้นตอนหรือ
    # "รายละเอียดเพิ่มเติม:" (ตัด ~60 ตัวอักษร) — ไม่มีอะไรเลยคืน list ว่าง
    desc = description or ''
    out = []
    for raw_line in desc.split('\n'):
        line = raw_line.strip()
        if line.startswith('🚗'):
            out.append(line)
            break
    lines = [l.strip() for l in desc.split('\n')]
    for i, line in enumerate(lines):
        is_steps_head = (line.endswith(':') and ('ขั้นตอน' in line or 'เตรียมตัว' in line)) \
            or line.startswith('รายละเอียดเพิ่มเติม')
        if is_steps_head:
            for nxt in lines[i + 1:]:
                if nxt and not nxt.startswith('(') and '[remind' not in nxt:
                    out.append(nxt[:60] + ('…' if len(nxt) > 60 else ''))
                    break
            break
    return out

# ===== รอบ 26 ข้อ 4: ใบนัดจากรูป "มีวันแต่ไม่มีเวลา" → ถามเวลากลับแทนการปล่อยเงียบ =====
# เคสจริงจากออดิตนัดอากง 12 พ.ย. 2569: อากงโพสต์นัดรวดเดียวหลายรายการช่วงบ่าย รายการ
# "อ. 1 ธ.ค. 2569 ห้องตรวจนิวเคลียร์" ไม่มีเวลา — นัดรายการนั้นไม่ลงปฏิทินและบอทไม่ถามอะไร
# กลับเลย กว่าจะรู้ว่านัดหายต้องรอ Muse มาเปิดปฏิทินเทียบทีละนัดในออดิตตอนเย็น
# บทเรียน: นัดที่ "เกือบครบ" (ถอดได้ มีวันที่ชัด ขาดแค่เวลา) ไม่ควรจบทางเดียวกับรูปทั่วไป
# ที่ต้องเงียบ — ขาดข้อมูลจุดเดียวให้ถามจุดนั้นกลับไปเลย ดีกว่าปล่อยนัด รพ. หายเงียบ ๆ
# กลไก: ที่จุดแยกนัดใน handle_image_message ถ้าผลถอดผ่าน validation แต่เวลาเป็นค่าตั้งต้น
# (time_is_default = ในรูปไม่มีเวลา) ให้เปลี่ยนจากเสนอร่าง 08:00 ตามเดิม เป็นเก็บผลถอดทั้งชุด
# ลง bot_state (หมดอายุ 30 นาที) แล้ว reply ถามว่า "นัดนี้กี่โมง" — สมาชิกตอบเป็นเวลาล้วน ๆ
# สั้น ๆ (เช่น "08.30" / "9 โมง") ระหว่างที่สถานะรออยู่ ให้เติมเวลาลงผลถอดแล้วสร้างอีเวนต์
# ผ่าน add_appt_to_calendar เส้นทางเดียวกับร่างใบนัดที่พิมพ์ "ตกลง" เป๊ะ ๆ (เตือน [1440, 30]
# + รายละเอียดลง description + ถามออกบ้านต่อ) ไม่สร้างเส้นทางลงปฏิทินชุดที่สอง
# ขอบเขตที่จงใจไม่ทำ: ไม่มีวันที่ด้วย = เงียบตามเดิม (กันบอทถามพร่ำเพรื่อกับรูปที่ถอดไม่รู้เรื่อง)
# และถ้าเขียน bot_state ไม่ได้ = ถอยไปเสนอร่างค่าตั้งต้น 08:00 แบบเดิม ไม่ให้โฟลว์พัง

PENDING_APPT_TIME_KEY_PREFIX = "pending_appt_time:"

def parse_bare_time_answer(text):
    # แยก "คำตอบที่เป็นเวลาล้วน ๆ" เช่น "08.30" / "8:30" / "9 โมง" / "เก้าโมงครึ่ง" → (ชม., นาที)
    # หรือ None — ต้องมีตัวจับรูปแบบตัวเลขล้วนแยกต่างหาก เพราะ parse_departure_time (ตัวแยก
    # เวลาชุดเดิมของบ้าน) มีด่านคำใบ้ที่รู้จักเฉพาะ ':' ไม่รู้จัก '.' ทั้งที่ในกลุ่มนี้เขียนเวลา
    # ด้วยจุดเป็นหลัก (เคสจริง 11 พ.ย. 2569: อาหนุ่ยพิมพ์ "ล้อหมุน 7.00 น." อากงพิมพ์
    # "ล้อหมุน 07.00") คำตอบ "08.30" เปล่า ๆ จึงหลุดด่านนั้นเงียบ ๆ — ส่วนรูปแบบคำพูด
    # ("9 โมง", "สองทุ่ม") ส่งต่อให้ parse_departure_time ชุดเดิมจัดการเหมือนคำตอบออกบ้าน
    t = (text or '').strip()
    if not t or len(t) > 20:
        return None
    m = re.fullmatch(r'(\d{1,2})[:.](\d{2})', t)
    if m:
        h, mm = int(m.group(1)), int(m.group(2))
        return (h, mm) if h <= 23 and mm <= 59 else None
    return parse_departure_time(t)

def store_pending_appt_time(scope, appt, now=None):
    # เก็บผลถอดใบนัด (ทั้งชุด) ลง bot_state รอคำตอบเวลา — คืน True ถ้าจำได้ (จำไม่ได้ห้ามถาม
    # เพราะบอทจะจำคำตอบไปสร้างนัดต่อไม่ได้ กลายเป็นคำถามลอย ๆ แบบร่างผีของรอบ 21/23)
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    payload = {'appt': appt, 'expires': (now + timedelta(minutes=30)).isoformat()}
    return write_state_value(PENDING_APPT_TIME_KEY_PREFIX + scope,
                             json.dumps(payload, ensure_ascii=False))

def load_pending_appt_time(scope, now=None):
    # รอบ 29 ข้อ A: แยกตัวโหลดสถานะ "รอเวลา" ออกมาใช้ร่วมกัน (ตัวจัดการคำตอบ 2 ตำแหน่ง
    # ใน handle_text_message + ตัวรวมรูปหลายใบของข้อ B) → คืน (key, appt) หรือ None
    # (ไม่มีสถานะ/อ่านไม่ได้/หมดอายุ — หมดอายุให้ล้างทิ้งตรงนี้เลย พฤติกรรมเดิมของรอบ 26)
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    if not scope:
        return None
    key = PENDING_APPT_TIME_KEY_PREFIX + scope
    ok, raw = read_state_value(key)
    if not ok or not raw:
        return None
    try:
        payload = json.loads(raw)
        appt = payload['appt']
        expires = datetime.fromisoformat(payload['expires']).astimezone(tz)
    except Exception:
        return None
    if now > expires:
        write_state_value(key, '')  # หมดอายุ 30 นาทีแล้ว — ล้างทิ้ง เงียบตามเดิม
        return None
    return key, appt

def parse_full_appt_answer(text, now):
    # รอบ 29 ข้อ A (เคสตัดไหม 27 พ.ย. 2569): สกัด (วันที่, เวลา) จาก "คำตอบเต็มประโยค"
    # เช่น "นัดตัดไหม เลื่อนเป็นเสาร์ที่ 28 พฤศจิกายน 2569 เวลา 10:00" — ของเดิมรับเฉพาะ
    # เวลาล้วน ๆ สั้น ๆ คำตอบที่พ่วง "วันใหม่" มาด้วยเลยไม่มีวันลงนัดได้ ทั้งที่ข้อมูลครบ
    # คืน (date_str 'YYYY-MM-DD' หรือ None, (ชม., นาที) หรือ None) — ไม่เจอชัด = None ห้ามเดา
    t = text or ''
    found_date = None
    # (1) รูปแบบ "28 พฤศจิกายน 2569" — วัน + ชื่อเดือนเต็ม (+ปี พ.ศ./ค.ศ. จะมีหรือไม่มีก็ได้)
    m = re.search(r'(\d{1,2})\s*(' + '|'.join(THAI_MONTHS[1:]) + r')\s*(\d{2,4})?', t)
    if m:
        try:
            day = int(m.group(1))
            month = THAI_MONTHS.index(m.group(2))
            if m.group(3):
                y = int(m.group(3))
                if y < 100:
                    y += 2500  # ปี พ.ศ. 2 หลัก เช่น "69" = 2569
                if y > 2400:
                    y -= 543  # พ.ศ. → ค.ศ.
                found_date = datetime(y, month, day).date()
            else:
                cand = datetime(now.year, month, day).date()
                if cand < now.date():
                    cand = datetime(now.year + 1, month, day).date()
                found_date = cand
        except ValueError:
            found_date = None
    if not found_date:
        # (2) รูปแบบสัมพัทธ์/ชื่อวัน — ใช้ตัวแยกวันของโฟลว์เลื่อนนัดชุดเดิม (พรุ่งนี้/มะรืน/วันที่ N/วันเสาร์)
        found_date = parse_reschedule_target_date(t, now)
    got_time = parse_reschedule_target_time(t)
    if not got_time:
        got_time = parse_bare_time_answer(t)  # เวลาล้วนแบบสั้น (ตัวนี้จำกัดความยาวเองอยู่แล้ว)
    return (found_date.strftime('%Y-%m-%d') if found_date else None), got_time

def _finish_pending_appt_time(event, key, appt):
    # ปิดโฟลว์ "รอเวลา": ลงนัดผ่าน add_appt_to_calendar เส้นทางเดียวกับร่าง "ตกลง" เป๊ะ ๆ
    # (เตือน [1440, 30] + รายละเอียดลง description + กฎยืนพื้นข้อ E + ถามออกบ้านต่อ)
    # แล้วประกอบข้อความยืนยันที่บอก "วัน/เวลาสุดท้าย" ชัด ๆ — เคสตัดไหมสอนว่า คำตอบที่
    # ฟังเหมือนยืนยันทั้งที่ไม่ได้ลงจริง คือความเสียหายที่สุดของโฟลว์นี้
    link = add_appt_to_calendar(appt)
    write_state_value(key, '')
    if not link:
        return "❌ ลงปฏิทินไม่สำเร็จครับ ลองส่งรูปใบนัดเข้ามาใหม่อีกครั้งนะครับ"
    LAST_EVENT['scope'] = qa_scope(event)
    # ขั้นตอนท้ายนัดเดียวกับร่างใบนัดที่ยืนยันด้วย "ตกลง": จำคำถามออกบ้านไว้ให้สมาชิกตอบต่อ
    remember_departure_question(normalize_person_names(appt['title']), qa_scope(event))
    tz = pytz.timezone('Asia/Bangkok')
    d = tz.localize(datetime.strptime(appt['date'], '%Y-%m-%d'))
    text = (f"📅 **ลงปฏิทินครอบครัวแล้วครับ!**\n"
            f"📌 {normalize_person_names(appt['title'])}\n"
            f"🗓 {fmt_thai_date(d)} เวลา {appt['time']} น.\n"
            f"🔔 แจ้งเตือนล่วงหน้า 1 วัน และ 30 นาทีครับ\n"
            f"{DEPARTURE_QUESTION}")
    if LAST_ERRAND_NOTE.get('text'):
        text += f"\n{LAST_ERRAND_NOTE['text']}"
        LAST_ERRAND_NOTE['text'] = None
    return text

def handle_pending_appt_time_answer(event, msg_text, now=None, early=False):
    # ตัวจัดการคำตอบของสถานะ "รอเวลา" — เรียก 2 ตำแหน่งใน handle_text_message:
    # (ก) ขั้น 0.495 (early=True) ก่อนประตู QA: รับเฉพาะคำตอบ "เต็มประโยค" ที่มีทั้ง
    #     วันใหม่+เวลา และอ้างถึงนัดที่รออยู่ (สตริงร่วมกับหัวข้อ ≥ 3 ตัวอักษร) —
    #     เคสตัดไหม 27 พ.ย. 2569: ถ้าไม่ดักตรงนี้ ประตู QA จะแย่งข้อความไปตอบเป็น
    #     รายการนัดก่อนทุกครั้ง เพราะข้อความมีคำว่า "นัด" (และเคยมี "ไหม" จากคำว่า
    #     ตัดไหม ก่อนแก้ด่านคำใบ้ในรอบนี้) ส่วนเวลาล้วน ๆ ในตำแหน่งนี้ "ไม่แตะ" —
    #     ปล่อยให้ขั้น 0.995 ตัดสินตามเดิม กันแย่งคำตอบของคำถามออกบ้าน (0.97)
    # (ข) ขั้น 0.995 (early=False) ท้ายสุดก่อนตัวแยกนัด: พฤติกรรมเดิมของรอบ 26
    #     (เวลาล้วน ๆ ผ่าน parse_bare_time_answer) + ลองอ่านเต็มประโยคซ้ำอีกชั้น
    # คืนข้อความตอบกลับ หรือ None (None = ไม่ใช่คำตอบของสถานะนี้ ปล่อยไหลตามปกติ)
    source = event.source
    scope = (getattr(source, 'group_id', None) or getattr(source, 'room_id', None)
             or getattr(source, 'user_id', None))
    tz = pytz.timezone('Asia/Bangkok')
    now = now or datetime.now(tz)
    loaded = load_pending_appt_time(scope, now)
    if not loaded:
        return None
    key, appt = loaded
    if is_reject_word(msg_text):
        # ตำแหน่งต้นโฟลว์: ถ้ามี "ร่างใบนัด" รออยู่ด้วย (คนละเคส) คำว่า "ไม่เอา" อาจหมายถึง
        # ร่างนั้น — ให้โฟลว์ร่าง (0.85) ได้สิทธิ์ก่อน สถานะรอเวลายังค้างต่อตามเดิม
        if early and PENDING_APPT.get('data') and PENDING_APPT.get('group_id') == scope:
            return None
        write_state_value(key, '')
        return (f"รับทราบครับ ไม่ลงนัด \"{normalize_person_names(appt.get('title', 'นัดหมาย'))}\" "
                f"นะครับ")
    # รอบ 29 ข้อ A: ลองอ่านแบบเต็มประโยค (มีวันใหม่พ่วงมา) ก่อนตัวอ่านเวลาล้วนของเดิม
    new_date, new_time = parse_full_appt_answer(msg_text, now)
    if new_time and (new_date or not early):
        if early and new_date:
            # ตำแหน่งต้นโฟลว์ต้องมั่นใจว่าพูดถึงนัดที่รออยู่จริง (กันแย่งข้อความเลื่อนนัด
            # ของนัดอื่นที่บังเอิญมีวัน+เวลาเหมือนกัน) — ชื่อหัวข้อต้องมีสตริงร่วม ≥ 3
            flat_msg = (msg_text or '').replace(' ', '')
            flat_title = (appt.get('title') or '').replace(' ', '')
            if _longest_common_substring_len(flat_msg, flat_title) < 3:
                return None
        appt = dict(appt)
        if new_date:
            appt['date'] = new_date
        hh, mm = new_time
        appt['time'] = f"{hh:02d}:{mm:02d}"
        appt['time_is_default'] = False
        return _finish_pending_appt_time(event, key, appt)
    if new_date and new_date != appt.get('date'):
        # มีวันใหม่แต่ยังไม่มีเวลา → อัปเดตวันในสถานะรอ แล้วถามเวลาของวันใหม่สั้น ๆ
        # (ตำแหน่งต้นโฟลว์: ข้ามถ้าข้อความหน้าตาเป็นข่าวเลื่อนนัดของนัดอื่น — โฟลว์เลื่อน
        # 0.98 ต้องได้ตีความก่อน แบบเดียวกับด่านคำว่า "ไม่เอา" ด้านบน)
        if early and any(w in (msg_text or '') for w in RESCHEDULE_WORDS):
            return None
        appt = dict(appt)
        appt['date'] = new_date
        if store_pending_appt_time(scope, appt, now):
            d = tz.localize(datetime.strptime(new_date, '%Y-%m-%d'))
            return (f"รับทราบครับ เปลี่ยนวันเป็น {fmt_thai_date(d)} ให้แล้ว — "
                    f"แล้วนัดนี้กี่โมงครับ? พิมพ์เวลาสั้น ๆ ได้เลยครับ "
                    f"(ถ้าไม่ลงนัดนี้ พิมพ์ \"ไม่เอา\")")
        return None
    if early:
        return None  # เวลาล้วน/ข้อความอื่นในตำแหน่งต้นโฟลว์ — ไม่แตะ (ดูคำอธิบายหัวฟังก์ชัน)
    # รับเฉพาะ "เวลาล้วน ๆ" สั้น ๆ ผ่าน parse_bare_time_answer (รูปแบบตัวเลขล้วนจับเอง
    # รูปแบบคำพูดใช้ตัวแยกเวลาชุดเดียวกับคำตอบออกบ้าน) — ข้อความอื่นระหว่างรอ = คืน None
    # ปล่อยไหลตามปกติ สถานะยังรอต่อจนหมดอายุ
    got = parse_bare_time_answer(msg_text)
    if not got:
        return None
    hh, mm = got
    appt = dict(appt)
    appt['time'] = f"{hh:02d}:{mm:02d}"
    appt['time_is_default'] = False
    return _finish_pending_appt_time(event, key, appt)

# ===== รอบ 17: @tag บอท = คุยกับบอทตรง ๆ =====
# เคสจริง 2 พ.ย. 2569: อาหนุ่ยพิมพ์ "@Bot A บ้านตั้งทอง วันพระเดือนนี้" ในกลุ่ม บอทเงียบสนิท เพราะ
# (1) โค้ดเดิมไม่เคยอ่านข้อมูล mention จาก LINE เลย และ (2) ประตู QA บังคับว่าต้องมีคำใบ้คำถาม
# (ไหม/วันไหน/...) ซึ่งประโยคของอาหนุ่ยไม่มี — นายต้องพิมพ์ซ้ำเป็น "วันพระเดือนนี้มีวันไหนบ้าง" บอทถึงตอบ
# หลักของรอบนี้ (นายเคาะ 3 พ.ย. 2569): คนที่ tag คือตั้งใจคุยกับบอทอยู่แล้ว สัญญาณ tag ใช้แทนรูปคำถามได้
# ส่วนข้อความที่ไม่ได้ tag ยังใช้ประตูเข้มแบบเดิมทุกอย่าง กันบอทแทรกกลางวงคุยของครอบครัว
# การตัดชื่อบอทออกจากข้อความตั้งแต่ต้นทางยังช่วยโฟลว์อื่นด้วย เช่น "@Bot A บอล" จะเหลือ "บอล" เข้าเมนูฟุตบอลพอดี
BOT_MENTION_MARKERS = ('@Bot A บ้านตั้งทอง', '@Bot A')

def split_bot_mention(event, text):
    # คืน (ถูกจ่าหน้าถึงบอทไหม, ข้อความที่ตัดชื่อบอทออกแล้ว) — อ่าน mention metadata แบบ defensive
    # (แต่ละเวอร์ชันของ SDK ตั้งชื่อฟิลด์ไม่เหมือนกัน) และสำรองด้วยตัวข้อความ "@Bot A ..." ที่ LINE แสดงจริง
    t = text or ''
    # รอบ 37: ล้างอักขระล่องหนก่อนทุกอย่าง — เคสจริง 4 ธ.ค. 2569: คำถามในกลุ่ม
    # ที่ใช้ @mention ถูก LINE แถม zero-width space (U+200B) แทรกกลางชื่อ
    # "อานุก" มาในข้อความ ตาเปล่าและ log ธรรมดามองไม่เห็น แต่ substring match
    # ชื่อคนพังเงียบ ๆ ทั้งสองตัวตรวจ (log รอบ 36: ข้อความหน้าตาเดียวกันเป๊ะ
    # ใน 1:1 จับชื่อได้ ในกลุ่มจับไม่ได้) ส่วน AI อ่านข้ามได้เลยตอบจากรายการ
    # ไม่กรองเนียน ๆ — ล้าง U+200B/U+200C/U+200D/U+FEFF ออกและแปลง NBSP
    # เป็นช่องว่างปกติตรงนี้ ทุกโฟลว์ปลายน้ำจะได้ข้อความสะอาดชุดเดียวกัน
    t = t.replace('\u00a0', ' ')
    # รอบ 38: เปลี่ยนจากรายการอักขระตายตัว (รอบ 37 พิสูจน์แล้วว่าไม่พอ — log
    # 11:37 น. บน build r37 ยังจับชื่อในกลุ่มไม่ได้) เป็นล้างอักขระหมวด Cf
    # (format characters) ทุกตัวตาม Unicode category แทน
    t = ''.join(c for c in t if unicodedata.category(c) != 'Cf')
    addressed = False
    # รอบ 47: เคสจริงเย็น 26 ธ.ค. 2569 อาหนุ่ยแท็กบอทแล้วพิมพ์ "เงียบจัง"
    # log เหลือข้อความหลังตัดชื่อบอทเป็น "เงียบจัง" แต่ addressed=False บอทจึงเงียบ
    # สัญญาณ mention จาก LINE/SDK มาได้หลายรูป (object, dict, is_self, isSelf)
    # ต้องอ่านทุกแบบ ไม่ผูกกับชื่อฟิลด์เดียว และ log เฉพาะรูปข้อมูลที่ไม่ใช่รหัสผู้ใช้
    try:
        mention = getattr(event.message, 'mention', None)
        mentionees = mention.get('mentionees') if isinstance(mention, dict) else getattr(mention, 'mentionees', None)
        seen = []
        for m in (mentionees or []):
            if isinstance(m, dict):
                is_self = m.get('isSelf', m.get('is_self', False))
                seen.append((m.get('index'), m.get('length'), bool(is_self)))
            else:
                is_self = getattr(m, 'isSelf', getattr(m, 'is_self', False))
                seen.append((getattr(m, 'index', None), getattr(m, 'length', None), bool(is_self)))
            if is_self:
                addressed = True
        if seen:
            print(f"[mention-route] mentionees={seen} addressed={addressed}")
    except Exception as e:
        print(f"[mention-route] parse error: {type(e).__name__}")
    for marker in BOT_MENTION_MARKERS:
        if marker in t:
            addressed = True
            t = t.replace(marker, ' ')
    # สำรองชั้นบีบอักขระ: mention อาจมีอักขระประกอบ/ช่องว่างแทรกจน marker ตรงตัวไม่ชน
    # บีบ Cf/Mn/Me และช่องว่างออกจากทั้งข้อความและ marker ก่อนเทียบเฉพาะชื่อบอท
    squeezed = ''.join(c for c in t if unicodedata.category(c) not in ('Cf', 'Mn', 'Me') and not c.isspace())
    for marker in BOT_MENTION_MARKERS:
        squeezed_marker = ''.join(c for c in marker if unicodedata.category(c) not in ('Cf', 'Mn', 'Me') and not c.isspace())
        if squeezed_marker and squeezed_marker in squeezed:
            addressed = True
            break
    return addressed, ' '.join(t.split())

@handler.add(MessageEvent, message=TextMessage)
def handle_text_message(event):
    try:
        user_id = event.source.user_id
        # รอบ 17: ตัดชื่อบอทออกจากข้อความที่ถูก tag มาตั้งแต่ต้นทาง และจำไว้ว่าข้อความนี้จ่าหน้าถึงบอท
        addressed_to_bot, msg_text = split_bot_mention(event, event.message.text)
        if not addressed_to_bot:
            early_morning_greeting(event, msg_text)

        # 0. คำสั่งเปิดแอปครัว: พิมพ์คีย์เวิร์ดสั้น ๆ บอทตอบลิงก์เว็บแอปทันที (ไม่ผ่าน AI ไม่ลง log ไม่ต้องดึงโปรไฟล์)
        if msg_text.strip().lower() in KITCHEN_KEYWORDS:
            if KITCHEN_APP_URL:
                line_bot_api.reply_message(
                    event.reply_token,
                    TextSendMessage(text=f"🍳💚 **ครัวและสุขภาพ บ้านตั้งทอง**\nเปิดดูเมนู สูตรอาหาร สต็อกวัตถุดิบ และอัปเดตสุขภาพครอบครัวได้ที่นี่:\n{KITCHEN_APP_URL}")
                )
            return

        sender_name = get_user_display_name(user_id, getattr(event.source, 'group_id', None))
        # พิมพ์ source id ลง log — ใช้หา FAMILY_GROUP_ID จาก Render Logs (ส่งข้อความในกลุ่มแล้วดูค่า group:)
        print(f"Source -> user:{user_id} group:{getattr(event.source, 'group_id', None)} room:{getattr(event.source, 'room_id', None)}")
        timestamp = event.timestamp
        thai_time = get_thai_time(timestamp)

        # 0.45 เมนูฟุตบอลไทยลีก (รอบ 13): พิมพ์ "ฟุตบอล" หรือ "บอล" สั้น ๆ -> ส่งการ์ด Flex 4 ปุ่มให้กดเลือก
        # วางไว้ก่อน QA เพราะนี่คือการ์ดเมนู ไม่ใช่คำถามตาราง — เงื่อนไขเป็นคำสั้น ๆ ตรงตัวเท่านั้น
        # กันบอทแทรกกลางประโยคคุยเรื่องบอลทั่วไปของครอบครัว (เช่น "วันนี้บอลแข่งกี่โมง" จะไม่โดนอันนี้)
        if msg_text.strip() in ('ฟุตบอล', 'บอล', 'เมนูฟุตบอล', 'ดูบอล'):
            line_bot_api.reply_message(event.reply_token, build_football_menu_flex())
            return

        # รอบ 27: พิมพ์ "ผลบอล" = ตอบผลการแข่งตรง ๆ และ "โปรแกรมบอล" = ตอบโปรแกรม
        # แข่งตรง ๆ ไม่ต้องอ้อมเปิดเมนูการ์ดแล้วกดปุ่มอีกชั้น — เคสจริง 22 พ.ย. 2569:
        # นายพิมพ์ "ผลบอล" ในแชต 1:1 แล้วบอทเงียบ เพราะคำนี้ไม่ใช่ทั้งคำเรียกเมนู
        # (ฟุตบอล/บอล) และไม่ใช่ป้ายปุ่ม (ผลการแข่ง) ต้องพิมพ์ "บอล" เรียกเมนูก่อน
        # ทั้งที่เจตนาชัดว่าอยากรู้ผลเลย ยังยึดเงื่อนไขคำสั้นตรงตัวแบบเดียวกับเมนูบอล:
        # ประโยคคุยทั่วไปที่มีคำพวกนี้ปน (เช่น "ผลบอลเมื่อคืนเป็นไงบ้าง") ไม่โดนอันนี้
        if msg_text.strip() in ('ผลบอล', 'ผลบอลเมื่อคืน', 'ผลบอลเมื่อวาน'):
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=football_results_text()))
            return

        if msg_text.strip() in ('โปรแกรมบอล',):
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=football_fixtures_text()))
            return

        # รอบ 16: พิมพ์ "อันดับตาราง" ตรง ๆ = ตอบตารางคะแนนเลย ไม่ต้องผ่านการ์ด
        # ต้องวางไว้ตรงนี้ (ก่อนขั้น 0.5 QA) เพราะคำว่า "ตาราง" เป็นคีย์เวิร์ดของโหมดถาม-ตอบตารางนัด —
        # ถ้าหลุดไปถึง QA บอทจะตอบเรื่องนัดหมายแทนอันดับฟุตบอล (เงื่อนไขตรงตัวสั้น ๆ แบบเดียวกับเมนูบอล
        # ประโยคคุยทั่วไปที่มีคำว่าอันดับตารางปนอยู่จะไม่โดนอันนี้)
        if msg_text.strip() in ('อันดับตาราง', 'ตารางคะแนน', 'อันดับบอล', 'ตารางบอล'):
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=football_table_text()))
            return

        # 0.495 (รอบ 29 ข้อ A) คำตอบเต็มประโยคของสถานะ "รอเวลา" ต้องมาก่อนประตู QA:
        # เคสตัดไหม 27 พ.ย. 2569 — บอทถามเวลาแล้ว นายตอบ "นัดตัดไหม เลื่อนเป็นเสาร์ที่
        # 28 พฤศจิกายน 2569 เวลา 10:00" แต่ประตู QA (0.5) แย่งข้อความไปตอบเป็นรายการนัด
        # ก่อน (มีคำว่า "นัด" + เคยมี "ไหม" จากคำว่า ตัดไหม) โฟลว์รอเวลาที่อยู่ท้ายสุด
        # (0.995) ไม่มีวันได้เห็นข้อความนั้น นัดเลยหายเงียบ ตำแหน่งนี้ให้ตัวจัดการรอเวลา
        # โหมด early ตรวจก่อน — มันรับเฉพาะคำตอบที่มีวัน+เวลาครบและอ้างถึงนัดที่รออยู่
        # เท่านั้น อย่างอื่นคืน None ไหลต่อตามเดิมทุกโฟลว์ (เวลาล้วน ๆ ก็ไม่แตะที่นี่
        # ปล่อย 0.995 ตัดสินท้ายสุดเหมือนเดิม กันแย่งคำตอบของคำถามออกบ้าน 0.97)
        try:
            _r = handle_pending_appt_time_answer(event, msg_text, early=True)
        except Exception as e:
            print(f"Pending appt time (early) flow error: {e}")
            _r = None
        if _r:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=_r))
            return

        # 0.46 (รอบ 41) ประกาศตารางหลายรายการ + คำยืนยันของเจ้าของโพสต์ — วางก่อน
        # ประตู QA เพราะประกาศแผนวันมีคำว่าแผน/ตารางปนอยู่ อาจโดน QA แย่งไปตอบ
        # เป็นรายการนัดแทน และคำยืนยันสั้น ๆ (ส่วนตัว/กลุ่ม/ตกลง) ต้องถูกตีความใน
        # บริบทของร่างที่ค้างอยู่ก่อนโฟลว์อื่น — อ่านจากข้อความดิบที่คงบรรทัดไว้
        # (msg_text ถูกบีบบรรทัดทิ้งใน split_bot_mention แล้ว แยกรายการไม่ได้)
        try:
            if handle_announcement_flow(event, clean_line_text_preserve_lines(event.message.text)):
                return
        except Exception as e:
            print(f"Announcement flow error: {e}")

        # 0.5 ถาม-ตอบตารางนัด/วันพระ: ถ้าเป็นคำถามเรื่องตาราง ให้ตอบจากปฏิทินจริงก่อน
        # (ตอบแล้วข้ามโหมดสร้างนัด แต่ยังไหลไปบันทึก log + แจ้งแอดมินตามปกติ)
        qa_answer = None
        follow_q = None
        # รอบ 26 ข้อ 5: คำสั่ง "สรุปนัดหาหมอทั้งหมด" — กิ่ง deterministic แยกก่อนทาง QA ปกติ
        # (ดู is_medical_summary_request/answer_medical_summary) เพราะกรอบปริยายของ QA คือ
        # 14 วัน จับนัดหมอข้ามเดือนไม่ได้ และคำตอบต้องเป็นรายการครบถ้วน ไม่ใช่ให้ AI เลือกเล่า
        # ตอบได้แล้วใช้ช่อง qa_answer เดิม (reply + จำหัวข้อ QA ต่อเนื่อง) เหมือนคำถามตารางอื่น
        # รอบ 30 ข้อ 1: สรุปนัด "รายคน" มาก่อนสรุปนัดหมอรวม — ข้อความระบุคนชัด
        # (เช่น "สรุปนัดอากง" เคส 1 ธ.ค. 2569) ต้องได้รายการของคนนั้น ไม่ใช่รายการ
        # รวมทุกคน และต้องไม่ไหลไปชนโหมดสรุปนัดจากบทสนทนา (ขั้น 0.7) ที่จับคำว่า
        # "สรุปนัด" เฉย ๆ อยู่แล้ว ถ้าข้อความเอ่ยเรื่องหมอ/โรงพยาบาลด้วย ให้กรอง
        # เฉพาะนัดการแพทย์ของคนนั้น (ธง hospital_only)
        # รอบ 31: ประตูปฏิทินส่วนตัว — คำนวณครั้งเดียวก่อนทุกกิ่งถาม-ตอบของขั้น
        # 0.5 (True เฉพาะแชต 1:1 ของนาย ดู qa_include_personal) แล้วส่งต่อให้
        # ทุกฟังก์ชันคำตอบของขั้นนี้ กิ่งอื่นของบอท (สร้างนัด/ตัวเตือน/ทักทาย)
        # ไม่ได้รับธงนี้และยังเห็นเฉพาะปฏิทินครอบครัวเหมือนเดิม
        _inc_personal = qa_include_personal(event)
        _person_asked = detect_person_summary_request(msg_text)
        print(f"[QA-route] text={msg_text!r} summary_person={_person_asked} addressed={addressed_to_bot} personal={_inc_personal} odd={[hex(ord(c)) for c in msg_text if ord(c) > 0x0E7F]}")
        if _person_asked:
            try:
                qa_answer = answer_person_summary(
                    _person_asked,
                    hospital_only=any(s in msg_text for s in MEDICAL_SUMMARY_SUBJECTS),
                    include_personal=_inc_personal)
            except Exception as e:
                print(f"Person summary error: {e}")
        elif is_medical_summary_request(msg_text):
            try:
                qa_answer = answer_medical_summary(include_personal=_inc_personal)
            except Exception as e:
                print(f"Medical summary error: {e}")
        elif addressed_to_bot and (not msg_text or any(k in msg_text for k in ('เงียบจัง', 'อยู่ไหม', 'ตื่นยัง', 'ทักหน่อย'))):
            # รอบ 47: เคสอาหนุ่ยแท็กบอทว่า "เงียบจัง" เย็น 26 ธ.ค. 2569 คนเรียกแบบนี้
            # ต้องการรู้ว่าบอทยังอยู่และวันนี้มีนัดอะไร ไม่ใช่เมนูสอนใช้อย่างเดียว
            try:
                _today = answer_schedule_question('วันนี้มีนัดอะไรบ้าง', include_personal=_inc_personal)
            except Exception as e:
                print(f"Schedule Q&A (ping) error: {e}")
                _today = None
            qa_answer = "อยู่ครับ ไม่ได้หลับ 😄\n" + (_today or "ถามสั้น ๆ ได้เลย เช่น 'ตารางวันนี้' 'วันพระเดือนนี้' 'อากาศวันนี้' หรือพิมพ์ 'ฟุตบอล' ครับ")
        elif addressed_to_bot and 'รูป' not in msg_text and not any(v in msg_text for v in QA_CREATE_VERBS + ['ฝากนัด', 'ลงนัด', 'สร้างนัด', 'ทำนัด']) and ('วันพระ' in msg_text or 'ลอยกระทง' in msg_text or match_holiday_keyword(msg_text) or any(k in msg_text for k in ('ตาราง', 'กำหนดการ', 'แผน', 'นัด'))):
            # รอบ 17: ถูก tag = คุยกับบอทตรง ๆ ไม่ต้องรอคำใบ้คำถาม (เคสอาหนุ่ย 2 พ.ย. 2569 ข้างบน)
            # กันไว้ 2 ชั้น: ข้อความขอสรุป "รูป" มีโฟลว์เฉพาะของมัน (บทเรียน 23 ต.ค.) และคำสั่งสร้างนัด
            # ชัด ๆ ต้องไหลไปโฟลว์สร้างนัดตามเดิม ไม่ใช่โดนแย่งมาตอบเป็นรายการนัด
            try:
                qa_answer = answer_schedule_question(msg_text, include_personal=_inc_personal)
            except Exception as e:
                print(f"Schedule Q&A (mention) error: {e}")
        elif is_image_summary_request(msg_text):
            # ขอสรุปจากรูป: ตอบตามจริงว่ายังทำไม่ได้ แทนที่จะหลุดไปตอบจากปฏิทิน (เคส 23 ต.ค. 2026)
            qa_answer = "ขออภัยครับ ตอนนี้บอทยังสรุปเนื้อหาจากรูปในแชตไม่ได้ครับ 📷 รูปถูกบันทึกเข้าชีตให้เรียบร้อยแล้ว ถ้าต้องการให้สรุปเป็นนัดหรือลงปฏิทิน พิมพ์รายละเอียดเป็นข้อความมาได้เลยครับ"
        elif is_schedule_question(msg_text):
            try:
                qa_answer = answer_schedule_question(msg_text, include_personal=_inc_personal)
            except Exception as e:
                print(f"Schedule Q&A error: {e}")
        if not qa_answer:
            # คำถามต่อเนื่องสั้น ๆ (เช่น "เดือนพย ละ" หลังเพิ่งถามเรื่องวันพระ) — ผูกกับหัวข้อ QA ล่าสุด
            follow_q = qa_followup_question(msg_text, qa_scope(event))
            if follow_q:
                try:
                    qa_answer = answer_schedule_question(follow_q, include_personal=_inc_personal)
                except Exception as e:
                    print(f"Schedule Q&A follow-up error: {e}")
        if qa_answer:
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=qa_answer))
            remember_qa('wan_phra' if 'วันพระ' in (follow_q or msg_text) else 'schedule', qa_scope(event))

        # 0.7 สรุปนัดจากบทสนทนา: ทริกเกอร์ขอร่างสรุป หรือคำยืนยัน/ปฏิเสธร่างที่รออยู่
        plan_handled = False
        if not qa_answer:
            try:
                plan_handled = handle_plan_flow(event, msg_text)
            except Exception as e:
                print(f"Plan flow error: {e}")

        # 0.8 สรุปเที่ยวบินจากรูปแผนเดินทาง: ทริกเกอร์ขอร่างถอดรูป หรือคำยืนยัน/ปฏิเสธร่างที่รออยู่
        travel_handled = False
        if not qa_answer and not plan_handled:
            try:
                travel_handled = handle_travel_flow(event, msg_text)
            except Exception as e:
                print(f"Travel flow error: {e}")

        # 0.85 โหมดใบนัดจากรูป: คำยืนยัน/ปฏิเสธร่างใบนัดที่เสนอไว้ หรือทริกเกอร์ให้ถอดรูปล่าสุดเป็นนัด (เพิ่ม 31 ต.ค. 2569 ข้อ 3)
        appt_handled = False
        if not qa_answer and not plan_handled and not travel_handled:
            try:
                appt_handled = handle_appt_flow(event, msg_text)
            except Exception as e:
                print(f"Appointment flow error: {e}")

        # 0.87 ถามพยากรณ์อากาศ/ฝุ่น "ล่าสุดตอนนั้น" ได้ตลอดวัน (รอบ 11) — ใช้ตัวดึงอากาศชุดเดียวกับทักทายเช้า
        # แต่กำกับเวลาที่ถามไว้ในหัวข้อความ กันสับสนว่าเป็นค่าของรอบเช้า; ระบุชื่อเมืองเดียวก็ตอบเมืองนั้นเมืองเดียว
        # รอบ 17: ถ้าถูก tag มาด้วย แค่มีคำเรื่องอากาศ/ฝุ่นก็ตอบเลย ไม่ต้องมีคำใบ้คำถาม (หลัก tag เดียวกับ QA)
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled and (is_weather_question(msg_text) or (addressed_to_bot and any(k in msg_text for k in WEATHER_KEYWORDS))):
            # รอบ 23 ข้อ 4(ข): ถามเป็นช่วงวัน → ตอบรายวัน 7 วัน + แนะนำวันแห้งสุดก่อน
            # (ดึงข้อมูลหลายวันไม่ได้ ค่อยถอยไปตอบแบบวันนี้ตามเดิมข้างล่าง)
            if is_weather_range_question(msg_text):
                range_ans = None
                try:
                    range_ans = answer_weather_range(msg_text)
                except Exception as e:
                    print(f"Weather range answer error: {e}")
                if range_ans:
                    line_bot_api.reply_message(event.reply_token, TextSendMessage(text=range_ans))
                    return
            now_str = datetime.now(pytz.timezone('Asia/Bangkok')).strftime('%H:%M')
            asked_cities = [c for c in WEATHER_CITIES if c[0] in msg_text] or WEATHER_CITIES
            wlines = [f"🌤 พยากรณ์ล่าสุด (เวลา {now_str} น.)"]
            got_weather = False
            for cname, clat, clon in asked_cities:
                w = fetch_city_weather(cname, clat, clon)
                if w:
                    wlines.append(w)
                    got_weather = True
            if not got_weather:
                wlines = ["ตอนนี้ดึงข้อมูลอากาศไม่ได้ ลองถามอีกครั้งนะครับ 🙏"]
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text="\n".join(wlines)))
            return

        # 0.9 คำสั่งต่อเนื่อง "เพิ่มแจ้งเตือนล่วงหน้า..." สำหรับนัดล่าสุดที่เพิ่งสร้าง (เพิ่ม 30 ต.ค. 2569)
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                reminder_reply = handle_add_reminder_request(event, msg_text)
            except Exception as e:
                print(f"Add reminder flow error: {e}")
                reminder_reply = None
            if reminder_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reminder_reply))
                return

        # 0.95 แนบข้อมูลติดต่อ (เบอร์/ลิงก์) ลงนัดล่าสุดที่เพิ่งสร้าง (เพิ่ม 31 ต.ค. 2569 ข้อ 2)
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                contact_reply = handle_contact_attach(event, msg_text)
            except Exception as e:
                print(f"Contact attach flow error: {e}")
                contact_reply = None
            if contact_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=contact_reply))
                return

        # 0.96 (รอบ 29 ข้อ E) คำตอบ "เช็กลิสต์หลังยืนยันนัด" (ขั้นตอนพิเศษ/เงื่อนไขผูก
        # นัดอื่น) — วางก่อนคำถามออกบ้าน 0.97 ได้อย่างปลอดภัยเพราะเช็กลิสต์เริ่มหลัง
        # คำถามออกบ้านจบเท่านั้น ทั้งสองสถานะจึงไม่ค้างพร้อมกัน และตัวจัดการเช็กลิสต์
        # มีด่านกันแย่งทริกเกอร์ของโฟลว์อื่นในตัว (สงสัย = คืน None ปล่อยไหลต่อ)
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                checklist_reply = handle_appt_checklist_answer(event, msg_text)
            except Exception as e:
                print(f"Appt checklist flow error: {e}")
                checklist_reply = None
            if checklist_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=checklist_reply))
                return

        # 0.97 คำตอบ "ออกบ้านกี่โมง" สำหรับนัดที่บอทเพิ่งถามไว้ตอนสร้างนัด (เพิ่ม 31 ต.ค. 2569 รอบ 7)
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                departure_reply = handle_departure_answer(event, msg_text)
            except Exception as e:
                print(f"Departure answer flow error: {e}")
                departure_reply = None
            if departure_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=departure_reply))
                return

        # 0.98 ตรวจจับ "การเลื่อนนัด" จากข้อความกลุ่มที่ไม่ได้ @ บอท (รอบ 23 ข้อ 7 —
        # ดู handle_reschedule_flow) วางไว้ก่อนขั้น 1 เพราะข่าวเลื่อนนัดไม่ใช่คำสั่งสร้างนัด
        # ถ้าหลุดไปให้ตัวแยกนัด (Gemini) ตีความ อาจกลายเป็นสร้างอีเวนต์ใหม่ซ้ำแทนการเลื่อนตัวเดิม
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                reschedule_reply = handle_reschedule_flow(event, msg_text, addressed_to_bot)
            except Exception as e:
                print(f"Reschedule flow error: {e}")
                reschedule_reply = None
            if reschedule_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reschedule_reply))
                return

        # 0.985 ร่างยืนยัน "การยกเลิกนัด" (รอบ 26 ข้อ 3 — ดู handle_cancel_flow) วางหลัง
        # โฟลว์เลื่อนนัด (0.98) เพราะข้อความ "ยกเลิกนัด" ชุดเดียวกันต้องให้โฟลว์เลื่อนได้
        # ตีความก่อน (มีวันใหม่ = เลื่อน ไม่ใช่ยกเลิก) และวางก่อนขั้น 1 กันข่าวยกเลิกหลุดไป
        # ให้ตัวแยกนัดตีความเป็นนัดใหม่ — การลบเกิดเมื่อมีคนพิมพ์ "ตกลง" เท่านั้น
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                cancel_reply = handle_cancel_flow(event, msg_text, addressed_to_bot)
            except Exception as e:
                print(f"Cancel flow error: {e}")
                cancel_reply = None
            if cancel_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=cancel_reply))
                return

        # 0.99 คำตอบร่าง "กันนัดซ้ำ" ของรอบ 25 (ดู handle_duplicate_draft_answer) —
        # วางไว้ก่อนขั้น 1 เพราะคำว่า "ใช่"/"แยก" ต้องถูกตีความในบริบทของร่างที่ค้างอยู่
        # ก่อนไหลไปตัวแยกนัด/โฟลว์อื่น (คำตอบไม่ใช่คำสั่งสร้างนัด และถ้าหลุดไปถึงตัวแยกนัด
        # อาจถูกตีความเป็นนัดใหม่อีกตัว) คำยืนยันชุดนี้ไม่ชนกับ "ตกลง"/"ไม่เอา" ของร่าง
        # รอบ 21/23 ที่ขั้น 0.98/1.5 จัดการอยู่
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                dup_answer_reply = handle_duplicate_draft_answer(event, msg_text)
            except Exception as e:
                print(f"Duplicate guard answer flow error: {e}")
                dup_answer_reply = None
            if dup_answer_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=dup_answer_reply))
                return

        # 0.995 คำตอบ "เวลา" ของใบนัดจากรูปที่บอทถามกลับไว้ (รอบ 26 ข้อ 4 —
        # ดู handle_pending_appt_time_answer) วางท้ายสุดก่อนขั้น 1 เพราะคำตอบเป็นเวลาล้วน ๆ
        # สั้นมาก ต้องให้โฟลว์คำตอบค้างอื่น (ออกบ้าน 0.97 / เลื่อน 0.98 / ยกเลิก 0.985 /
        # กันนัดซ้ำ 0.99) ได้สิทธิ์ตีความก่อน และต้องมาก่อนตัวแยกนัดขั้น 1 ไม่งั้นข้อความ
        # อย่าง "08.30" จะหลุดไปให้ Gemini ตีความเปล่า ๆ
        if not qa_answer and not plan_handled and not travel_handled and not appt_handled:
            try:
                appt_time_reply = handle_pending_appt_time_answer(event, msg_text)
            except Exception as e:
                print(f"Pending appt time answer error: {e}")
                appt_time_reply = None
            if appt_time_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=appt_time_reply))
                return

        # 1. ตรวจสอบนัดหมายปฏิทิน (ข้ามถ้าตอบคำถามไปแล้วในข้อ 0.5 หรือจัดการในข้อ 0.7/0.8)
        cal_intent = None if (qa_answer or plan_handled or travel_handled or appt_handled) else parse_calendar_intent(msg_text)
        if cal_intent and cal_intent.get("is_calendar"):
            summary = normalize_person_names(cal_intent.get("summary", "นัดหมายครอบครัว"))
            start_time = cal_intent.get("start_time")
            reminder_list = cal_intent.get("reminder_minutes", [30])
            if isinstance(reminder_list, (int, float)):
                reminder_list = [int(reminder_list)]
            # นัด รพ. ที่พิมพ์สั่งตรง ๆ ก็ใช้กฎเดียวกัน: เติมเตือนล่วงหน้า 1 วันให้เสมอ (รอบ 7)
            reminder_list = ensure_hospital_reminders(reminder_list, msg_text, summary)
            recurrence = cal_intent.get("recurrence")
            recurrence_days = cal_intent.get("recurrence_days") or []

            if start_time:
                # รอบ 25 ข้อ 2: ด่านกันนัดซ้ำ — ก่อนสร้างจริง เช็กว่านัดใหม่น่าสงสัยว่าซ้ำ
                # กับอีเวนต์เดิมวันเดียวกันไหม (ดู find_suspected_duplicate — เคสต้นเหตุคือ
                # อีเวนต์ "ล้อหมุนไปเจาะเลือด" ที่เกิดจากบทสนทนาต่อเนื่องเรื่องนัด รพ. เดิม
                # เช้า 11 พ.ย. 2569) สงสัย → โพสต์ร่างถามยืนยันก่อน ไม่สร้างอะไรทั้งนั้น
                # ส่วนการสร้างจริงย้ายไปอยู่ใน create_calendar_appointment เพื่อให้คำตอบ
                # "แยก" ของร่างสร้างผ่านเส้นทางเดียวกันเป๊ะ ๆ
                dup_match = find_suspected_duplicate(summary, start_time, recurrence)
                if dup_match:
                    draft_reply = propose_duplicate_draft(event, summary, start_time, reminder_list,
                                                          recurrence, recurrence_days, msg_text, dup_match)
                    if draft_reply:
                        line_bot_api.reply_message(event.reply_token, TextSendMessage(text=draft_reply))
                        return
                    # เสนอร่างไม่ได้ (เช่น ชีต bot_state เขียนไม่สำเร็จ) — ถอยไปสร้างตามปกติ
                    # กันนัดของสมาชิกหายเงียบเพราะด่านกันซ้ำเอง
                _created, reply_text = create_calendar_appointment(event, summary, start_time, reminder_list,
                                                                   recurrence, recurrence_days, msg_text)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply_text))
                return

        # 1.5 ร่างนัดรอบถัดไปจากข้อความรายงาน (รอบ 21 — ดู handle_followup_report)
        # วางไว้หลังขั้น 1 เพราะข้อความที่เป็นคำสั่งนัดจริงต้องลงนัดก่อน ส่วนข้อความคุยทั่วไป
        # ที่ไม่ใช่คำสั่ง (รายงานผล + รอบต่อไป) จะมาถึงจุดนี้ — ถ้าโฟลว์นี้ตอบ (เสนอร่าง/
        # ยืนยันร่าง) ให้จบข้อความนี้เลย ไม่ต้องไหลไปลง log ซ้ำแบบข้อความที่บอทตอบแล้วข้ออื่น ๆ
        if not (qa_answer or plan_handled or travel_handled or appt_handled):
            try:
                followup_reply = handle_followup_report(event, msg_text)
            except Exception as e:
                print(f"Followup report flow error: {e}")
                followup_reply = None
            if followup_reply:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=followup_reply))
                return

        # 2. บันทึกข้อความทั่วไปลง Google Sheets
        category, summary_text = analyze_text_with_gemini(msg_text)
        for attempt in range(3):
            try:
                sheet = get_sheet()
                sheet.append_row([thai_time, sender_name, category, "-", summary_text])
                break
            except Exception as e:
                print(f"Attempt {attempt+1} - Error saving to Google Sheets: {e}")
                time.sleep(1)

        # 3. ส่ง Log รายงานส่วนตัวไปหาแอดมินโดยตรง (push — เปิดเฉพาะเมื่อ TRAIN_PUSH_ENABLED=1 กันโควตาหมด)
        if ADMIN_USER_ID and TRAIN_PUSH_ENABLED:
            admin_msg = (
                f"📝 **[Train] แจ้งเตือนข้อความใหม่**\n\n"
                f"👤 ผู้ส่ง: {sender_name}\n"
                f"📁 หมวดหมู่: {category}\n"
                f"💬 ข้อความ: {summary_text}\n"
                f"⏰ เวลา: {thai_time}"
            )
            try:
                line_bot_api.push_message(ADMIN_USER_ID, TextSendMessage(text=admin_msg))
            except Exception as e:
                print(f"Error sending admin log: {e}")

        # ข้อ 5: มาถึงจุดนี้แปลว่าข้อความนี้บอทไม่ได้ตอบอะไรเลย (ทุกโฟลว์ที่ตอบจะ return ออกไปก่อน)
        # ถ้าเป็นข้อความแรกของเช้านี้ในกลุ่มครอบครัว ใช้ reply token ที่ยังว่างอยู่ทักทาย + บอกอากาศ
        maybe_morning_greeting(event)

    except Exception as e:
        print(f"Error handling message: {e}")

# หมายเหตุ: decorator ลงทะเบียน handler รูปภาพอยู่ที่ def handle_image_message ด้านล่างโดยตรง
# ห้ามแทรก def อื่นคั่นระหว่าง decorator กับ def ของมัน — บทเรียน hotfix เทสต์สด 27 พ.ย. 2569
# ===== รอบ 29 ข้อ B: รูปหลายใบของนัดเดียวกัน — รวมเข้ากับเคสที่ค้างอยู่ =====
# เคสจริง 27 พ.ย. 2569 สองรูปแบบ: (ก) ใบนัดคลินิกประสาท 8 ธ.ค. มาพร้อม "ใบขั้นตอน
# วันนัด" แยกอีกใบ — ระบบเดิมเปิด 2 โฟลว์แข่งกัน (ใบหนึ่งเป็นร่างรอตกลง อีกใบเป็น
# สถานะรอเวลา) เนื้อหาขั้นตอนเกือบหาย (ข) ใบอาชีวเวชกรรม "ใบเดียวกัน" ถูกส่ง 2 รูป
# (สแกน + ภาพถ่าย) กลายเป็นร่างรอตกลงซ้ำ 2 ใบ — โชคดีวันนั้นกด "ตกลง" ครั้งเดียว
# เลยลงแค่อีเวนต์เดียว ไม่งั้นได้นัดซ้ำในปฏิทิน วิธีแก้คือ "รวมตอนมาถึง" (merge-on-
# arrival): เทียบคีย์เคสกับร่าง/สถานะรอเวลาที่ค้างอยู่ใน scope เดียวกันทันทีที่ถอดรูป
# เสร็จ — ห้ามหน่วง/รอรวมหลายรูปใน webhook เพราะ reply token มีอายุจำกัด

def _appt_case_key_match(a, b):
    # คีย์จับคู่ว่า appt สองก้อนคือ "นัดเดียวกัน" ไหม: วันที่ต้องตรงเสมอ และ
    # (ชื่อผู้ป่วยตรงกัน — เทียบแบบตัดช่องว่าง เพราะชื่อในหัวข้อฝังคำว่า "พา...ไป") หรือ
    # (ไม่มีชื่อผู้ป่วยให้เทียบ → แผนก/หัวข้อต้องมีสตริงร่วมยาว ≥ 4 ตัวอักษร)
    # ชื่อคนละคนหรือวันคนละวัน = คนละเคสเด็ดขาด ห้ามรวม (รวมผิดเคสน่ากลัวกว่าซ้ำ)
    if not a or not b or a.get('date') != b.get('date'):
        return False
    pa = (a.get('patient_name') or '').replace(' ', '')
    pb = (b.get('patient_name') or '').replace(' ', '')
    if pa and pb:
        return pa == pb
    if pa != pb:
        return False  # ฝั่งหนึ่งมีชื่อ อีกฝั่งไม่มี — ไม่เสี่ยงรวม
    key_a = ((a.get('department') or '') + (a.get('title') or '')).replace(' ', '')
    key_b = ((b.get('department') or '') + (b.get('title') or '')).replace(' ', '')
    return _longest_common_substring_len(key_a, key_b) >= 4

def _merge_appt_fields(base, extra):
    # รวมข้อมูลใบใหม่ (extra) เข้าเคสเดิม (base): เติมเฉพาะช่องที่ base ว่าง,
    # เวลา "จริง" (ไม่ใช่ค่าตั้งต้น 08:00) ชนะค่าตั้งต้นเสมอ, โน้ต/ขั้นตอนที่ยังไม่มี
    # ต่อท้าย — ข้อมูลที่สมาชิกยืนยันไปแล้วในเคสเดิมห้ามถูกใบใหม่ทับเงียบ ๆ
    merged = dict(base)
    for f in ('patient_name', 'title', 'department', 'hospital', 'steps_title'):
        if not merged.get(f) and extra.get(f):
            merged[f] = extra[f]
    if extra.get('time') and not extra.get('time_is_default'):
        if merged.get('time_is_default') or not merged.get('time'):
            merged['time'] = extra['time']
            merged['time_is_default'] = False
    if extra.get('note') and extra['note'] not in (merged.get('note') or ''):
        merged['note'] = ((merged.get('note') or '') + ' ' + extra['note']).strip()
    seen = set(merged.get('steps') or [])
    steps = list(merged.get('steps') or [])
    for s in (extra.get('steps') or []):
        if s not in seen:
            steps.append(s)
            seen.add(s)
    merged['steps'] = steps[:12]
    return merged

def try_merge_pending_appt_image(event, scope, new_appt):
    # จุดรวมตอนรูปมาถึง (เรียกใน handle_image_message ขั้น 3.5 ก่อนโฟลว์เดิม):
    # คืนข้อความตอบกลับสั้น ๆ เมื่อรวมสำเร็จ (หรือใบซ้ำเป๊ะ ไม่ต้องทำอะไรเพิ่ม)
    # คืน None เมื่อไม่มีเคสค้าง/คนละเคส → ปล่อยโฟลว์เดิมทำงานตามปกติ
    tz = pytz.timezone('Asia/Bangkok')
    now = datetime.now(tz)
    # (1) ชน "ร่างรอตกลง" ที่ค้างอยู่ → รวมแล้วโชว์ร่างที่รวมแล้วให้ตรวจใหม่
    if (PENDING_APPT.get('data') and PENDING_APPT.get('group_id') == scope
            and PENDING_APPT.get('expires') and now <= PENDING_APPT['expires']):
        old = PENDING_APPT['data']
        if _appt_case_key_match(old, new_appt):
            merged = _merge_appt_fields(old, new_appt)
            if merged == old:
                return ("รับทราบครับ รูปนี้เป็นใบเดียวกับร่างนัดที่รออยู่เมื่อกี้ "
                        "ข้อมูลเหมือนเดิม ไม่ต้องทำอะไรเพิ่มครับ")
            PENDING_APPT['data'] = merged
            PENDING_APPT['expires'] = now + timedelta(minutes=10)
            return ("📎 รูปนี้เป็นอีกใบของนัดเดียวกัน บอทรวมข้อมูลเข้ากับร่างที่รออยู่ให้แล้วครับ\n"
                    + format_appt_draft(merged))
    # (2) ชน "สถานะรอเวลา" ที่ค้างอยู่ → รวมข้อมูลเข้าเคสเดิม (ใบขั้นตอนที่ตามมาทีหลัง
    #     เคส 8 ธ.ค. จะได้ไม่เปิดร่างแข่ง) ถ้าใบใหม่มีเวลาจริงมาด้วย = ปิดโฟลว์ลงนัดเลย
    loaded = load_pending_appt_time(scope, now)
    if loaded:
        key, old = loaded
        if _appt_case_key_match(old, new_appt):
            merged = _merge_appt_fields(old, new_appt)
            if merged.get('time') and not merged.get('time_is_default'):
                return _finish_pending_appt_time(event, key, merged)
            if merged != old:
                store_pending_appt_time(scope, merged, now)
                return ("📎 รับใบขั้นตอน/รายละเอียดเพิ่มของนัดนี้แล้วครับ บอทรวมเก็บไว้กับ"
                        "นัดที่รอเวลาอยู่ — เหลือแค่นัดนี้กี่โมงครับ? พิมพ์เวลาสั้น ๆ ได้เลยครับ")
            return ("รับทราบครับ รูปนี้เป็นใบเดียวกับนัดที่กำลังรอเวลาอยู่ "
                    "เหลือแค่นัดนี้กี่โมงครับ?")
    return None

# hotfix 27 พ.ย. 2569 (เทสต์สด r29): รอบ 29 แทรกฟังก์ชันช่วยของข้อ B คั่นระหว่าง decorator
# บรรทัดถัดไปกับ def handle_image_message — Python ผูก decorator กับ "def แรกที่ตามมา"
# ซึ่งกลายเป็น _appt_case_key_match รูปภาพทุกใบเลยเรียกฟังก์ชันจับคู่เคสด้วย MessageEvent
# จน AttributeError และบอทเงียบสนิท (log 11:21 น.) กฎ: decorator ต้องติดกับ def ของมันเสมอ
@handler.add(MessageEvent, message=ImageMessage)
def handle_image_message(event):
    try:
        user_id = event.source.user_id
        sender_name = get_user_display_name(user_id, getattr(event.source, 'group_id', None))
        thai_time = get_thai_time(event.timestamp)
        print(f"Source -> user:{user_id} group:{getattr(event.source, 'group_id', None)} room:{getattr(event.source, 'room_id', None)}")

        # 1) ดาวน์โหลดรูปจาก LINE
        content = line_bot_api.get_message_content(event.message.id)
        image_bytes = b"".join(chunk for chunk in content.iter_content())
        if not image_bytes:
            print("Empty image content")
            return

        # 2) อัปโหลดขึ้น Cloudinary + ให้ AI บรรยายรูป
        image_url = upload_image_to_cloudinary(image_bytes, f"img_{event.message.id}")
        category, summary_text = analyze_image_with_gemini(image_bytes)

        # 3) บันทึกลง Sheets รูปแบบเดียวกับ log ฉบับเดิม: คอลัมน์ G = รูปตัวอย่าง (=IMAGE), H = ลิงก์ Cloudinary
        image_formula = f'=IMAGE("{image_url}")' if image_url else ""
        append_log_row([thai_time, sender_name, category, "-", summary_text, 0, image_formula, image_url or ""])

        # 3.5) โหมดใบนัด: รูปที่ส่งเข้ามา ลองสกัดใบนัด — ผ่าน validation เข้มเท่านั้นถึงเสนอร่าง
        # (เดิมล็อกเฉพาะกลุ่มที่ group_id ตรง FAMILY_GROUP_ID เป๊ะ ๆ — เทสต์สด 31 ต.ค. นายเทสต์ในแชตที่ group_id
        # ไม่ตรงเงื่อนไขนั้น บอทเลยเงียบสนิททั้งที่ฟังก์ชันสกัดพร้อมทำงาน รอบนี้เปิดทุกแชต (กลุ่ม/เดี่ยว) เพราะ
        # โฟลว์นี้ปลอดภัยในตัวเอง: ต้องผ่าน validation + มีคนพิมพ์ยืนยันก่อนลงปฏิทินเสมอ ร่างผูกกับ scope ของแชตนั้น)
        slip_replied = False
        try:
            appt_scope = (getattr(event.source, 'group_id', None) or getattr(event.source, 'room_id', None)
                          or getattr(event.source, 'user_id', None))
            if appt_scope:
                appt = extract_appointment_from_image(image_bytes)
                print(f"Appointment extract: is_appointment={bool(appt and appt.get('is_appointment'))}")
                if appt and appt.get('is_appointment'):
                    # รอบ 26 ข้อ 4: ผลถอดมีวันที่ชัดแต่ "ไม่มีเวลา" (time_is_default = validate
                    # เติมค่าตั้งต้น 08:00 ให้เพราะในรูปไม่มีเวลา) — แทนที่จะเสนอร่างค่าตั้งต้น
                    # เงียบ ๆ แบบเดิม ให้ถามเวลากลับไปก่อน (เคสนัดนิวเคลียร์ 1 ธ.ค. 2569 ของอากง
                    # ที่นัดหายเงียบจากปฏิทิน) เก็บผลถอดลง bot_state รอคำตอบ 30 นาที
                    # (ดู handle_pending_appt_time_answer) — จำสถานะไม่ได้ให้ถอยไปร่างเดิม
                    # รอบ 29 ข้อ B: ถ้ารูปนี้เป็นอีกใบของ "นัดเดิม" ที่กำลังค้างอยู่ (ร่างรอ
                    # ยืนยัน หรือสถานะรอเวลา) ให้รวมเข้ากับเคสเดิมแทนการเปิดโฟลว์ใหม่ —
                    # เคสจริง 27 พ.ย. 2569: ใบนัดประสาท 8 ธ.ค. + ใบขั้นตอนแยกอีกใบ กลายเป็น
                    # สองโฟลว์แข่งกัน และใบอาชีวเวชกรรมใบเดียวกันถูกส่ง 2 รูป (สแกน+ถ่าย)
                    # กลายเป็นร่างซ้ำ 2 ใบ (ดู try_merge_pending_appt_image)
                    merged_reply = try_merge_pending_appt_image(event, appt_scope, appt)
                    if merged_reply:
                        line_bot_api.reply_message(event.reply_token, TextSendMessage(text=merged_reply))
                        slip_replied = True
                    else:
                        asked_time = False
                        if appt.get('time_is_default') and store_pending_appt_time(appt_scope, appt):
                            d = pytz.timezone('Asia/Bangkok').localize(
                                datetime.strptime(appt['date'], '%Y-%m-%d'))
                            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=(
                                f"📋 เห็นนัด \"{normalize_person_names(appt['title'])}\" "
                                f"วันที่ {fmt_thai_date(d)} ครับ แต่ในรูปไม่มีเวลา — นัดนี้กี่โมงครับ?\n"
                                f"พิมพ์เวลาสั้น ๆ ได้เลย (เช่น \"08.30\" หรือ \"9 โมง\") "
                                f"บอทจะลงปฏิทินให้ทันทีครับ ถ้าไม่ลงนัดนี้ พิมพ์ \"ไม่เอา\" "
                                f"(รอคำตอบ 30 นาทีครับ)")))
                            slip_replied = True
                            asked_time = True
                        if not asked_time:
                            PENDING_APPT['data'] = appt
                            PENDING_APPT['expires'] = datetime.now(pytz.timezone('Asia/Bangkok')) + timedelta(minutes=10)
                            PENDING_APPT['group_id'] = appt_scope
                            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=format_appt_draft(appt)))
                            slip_replied = True
        except Exception as e:
            print(f"Appointment slip extract error: {e}")

        # 4) แจ้งแอดมิน (แนบลิงก์รูปให้กดดูได้)
        notify_admin(sender_name, category, f"📷 {summary_text}", thai_time, image_url)

        # ข้อ 5: ถ้ารอบนี้ยังไม่ได้ใช้ reply token (ไม่ได้เสนอร่างใบนัด) ใช้ทักทายเช้าได้
        if not slip_replied:
            maybe_morning_greeting(event)
    except Exception as e:
        print(f"Error handling image message: {e}")

@handler.add(MessageEvent, message=StickerMessage)
def handle_sticker_message(event):
    try:
        early_morning_greeting(event)
        user_id = event.source.user_id
        sender_name = get_user_display_name(user_id, getattr(event.source, 'group_id', None))
        thai_time = get_thai_time(event.timestamp)
        print(f"Source -> user:{user_id} group:{getattr(event.source, 'group_id', None)} room:{getattr(event.source, 'room_id', None)}")

        sticker_id = event.message.sticker_id
        package_id = event.message.package_id
        # รูปประจำตัวสติ๊กเกอร์จาก CDN ของ LINE
        sticker_url = f"https://stickershop.line-scdn.net/stickershop/v1/sticker/{sticker_id}/android/sticker.png"
        summary_text = f"ส่งสติ๊กเกอร์ (package {package_id} / sticker {sticker_id})"

        append_log_row([thai_time, sender_name, "สติ๊กเกอร์", "-", summary_text, 0, f'=IMAGE("{sticker_url}")', sticker_url])
        notify_admin(sender_name, "สติ๊กเกอร์", f"😊 {summary_text}", thai_time, sticker_url)
        # ข้อ 5: สติ๊กเกอร์ไม่เคยใช้ reply token เลย เป็นตัวกระตุ้นทักทายเช้าได้เหมือนข้อความคุยเล่น
        maybe_morning_greeting(event)
    except Exception as e:
        print(f"Error handling sticker message: {e}")

@handler.add(PostbackEvent)
def handle_postback(event):
    # ตัวรับสัญญาณ "ปุ่มกด" (postback) — เกิดใหม่พร้อมเมนูฟุตบอลรอบ 13 (ก่อนหน้านี้บอทไม่เคยใช้ปุ่มเลย)
    # ปุ่มแต่ละปุ่มฝังค่า data ไว้ตอนสร้างการ์ด (เช่น football:fixtures) พอกด LINE จะส่งค่านั้นกลับมาที่นี่
    # ชุดปุ่มในอนาคตให้เพิ่มแขนงโดยดูคำขึ้นต้นของ data เป็นหลัก จะได้ไม่ชนกัน
    try:
        data = (event.postback.data or '') if getattr(event, 'postback', None) else ''
        print(f"Postback received: {data}")
        if data.startswith('football:'):
            mode = data.split(':', 1)[1]
            if mode == 'fixtures':
                text = football_fixtures_text()
            elif mode == 'results':
                text = football_results_text()
            elif mode == 'table':
                text = football_table_text()
            elif mode in FOOTBALL_TEAMS:
                text = football_team_text(mode)
            else:
                return
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=text))
    except Exception as e:
        print(f"Postback handling error: {e}")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
