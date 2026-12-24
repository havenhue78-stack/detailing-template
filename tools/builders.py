"""Adds the December 2026 builder demos to src/clients.json. Run once from the repo root, then build.py."""
import json
p='src/clients.json';c=json.load(open(p,encoding='utf-8'))
G="https://lh3.googleusercontent.com/gps-cs-s/"
A=lambda e,n,r:{"et":e,"en":n,"ru":r}
P=lambda i,*a:{"src":G+i,"alt":A(*a)}
S=lambda i,*a:{"id":"photo-"+i,"alt":A(*a)}
call=A("Helista ja lepi aeg kokku","Call to agree a time","Позвоните и договоритесь о времени")
wk=lambda a,b:{str(d):[a,b] for d in range(1,6)}
def svc(rows):  # (et name, et text, en name, en text, ru name, ru text, price, et time, en time, ru time)
    return {"et":[[r[0],r[1],r[6],r[7]] for r in rows],"en":[[r[2],r[3],r[6],r[8]] for r in rows],"ru":[[r[4],r[5],r[6],r[9]] for r in rows]}
def add(k,name,phone,address,city,hours,open_,paint,rows,lead,title,short=None,email="",rating=None,n=None,photos=None,stock=None,sizes=None):
    d={"name":name,"short":short or name,"city":city,"phone":phone,"email":email,"address":address,"hours":hours,"rating":rating,"lang":"et","demo":"real","niche":"build","skipHolidays":True,"open":open_,"paint":paint,"theme":"light","lead":lead,
       "t":{l:{"hTitle":title[l],**({"sizes":sizes[l]} if sizes else {})} for l in title}}
    if rows:d["svc"]=svc(rows)
    if n:d["ratingCount"]=n
    if photos:d["photos"]=photos
    if stock:d["stock"]=stock
    c[f"demos/{k}/index.html"]=d
M2=A(["Kuni 100 m²","100–200 m²","Üle 200 m²"],["Up to 100 m²","100–200 m²","Over 200 m²"],["До 100 м²","100–200 м²","Более 200 м²"])
BIG=A(["Väike","Keskmine","Suur"],["Small","Medium","Large"],["Малый","Средний","Большой"])
W=lambda a,b:(f"{a}–{b} nädalat",f"{a}–{b} weeks",f"{a}–{b} нед.")
M=lambda a,b:(f"{a}–{b} kuud",f"{a}–{b} months",f"{a}–{b} мес.")
D=lambda a,b:(f"{a}–{b} päeva",f"{a}–{b} days",f"{a}–{b} дн.")
E917=A("E–R 9–17","Mon–Fri 9–17","Пн–Пт 9–17")

add("amark","Amark Ehitus OÜ","+372 5335 9993","Kooli põik 3-10, Saverna, 63418 Põlvamaa",A("Põlvamaal ja Lõuna-Eestis","in Põlva County and South Estonia","в Пылвамаа и Южной Эстонии"),E917,wk(9,17),["#b45309","#f59e0b","#1c1917"],[
 ("Eramu ehitus","Maja vundamendist katuseni, ühe lepinguga.","House building","A house from foundation to roof, under one contract.","Строительство дома","Дом от фундамента до крыши, один договор.","49000",*M(4,8)),
 ("Puitmajad ja karkass","Puitkarkass, laudis ja soojustus.","Timber houses and frames","Timber frame, cladding and insulation.","Деревянные дома и каркас","Каркас, обшивка и утепление.","19000",*M(2,4)),
 ("Katusetööd","Uus katus, rullmaterjal ja plekk, koos aluskattega.","Roofing","New roofs in felt or metal, underlay included.","Кровельные работы","Новая крыша, рулонная или металл, с подкладкой.","5900",*W(1,3)),
 ("Fassaad ja laudis","Puitfassaad, soojustus ja viimistlus.","Facades and cladding","Timber facades, insulation and finishing.","Фасад и обшивка","Деревянный фасад, утепление и отделка.","4900",*W(1,4)),
 ("Terrassid","Puitterrass koos aluse ja treppidega.","Terraces","Timber terraces with base and steps.","Террасы","Деревянная терраса с основанием и ступенями.","1900",*W(1,2)),
 ("Ühiskondlikud hooned","Depood, laod ja teised hooned.","Public buildings","Depots, storage and other buildings.","Общественные здания","Депо, склады и другие здания.","90000",*M(6,12))],
 A("Eramud, puitmajad, katused ja ühiskondlikud hooned Põlvamaal ja mujal Lõuna-Eestis.","Houses, timber homes, roofs and public buildings in Põlva County and across South Estonia.","Дома, деревянные постройки, крыши и общественные здания в Пылвамаа и Южной Эстонии."),
 A("Eramust päästedepooni","From homes to fire stations","От дома до пожарного депо"),short="Amark Ehitus",sizes=M2,rating=5.0,n=2,
 photos=[P("ALf8eb6up3plvRZOJ2vc04Nuf0RlYDwPSH7_tpwbYT1-w6FzD2bsos5UGm2y1V1hBhvova-Iq6BG2qCZN1o2A7DkBKRbTIJiKo-VYjDHH8LgjKjMVrpBvywUnasaH8c7Er_84jsOwAUny__uPlC2","Klaasist otsaseinaga eramu","A house with a glazed gable","Дом со стеклянным фасадом"),
 P("ALf8eb7ZbOA-8DZBE7eAVej-cW0NNLcdxGofJErweI6dPz5U_CjbeCYjG-xOl7ywqqODBv_DaXz8eH-c5j9W2BxCaz_S6vuF9xpmMPK23FJ98fPOTXTREBA_3KXHkb4xUMUHQsgAWMZDXNY5iDb8","Puitvoodriga maja","A timber-clad house","Дом с деревянной обшивкой"),
 P("ALf8eb50rr0GUH5O_JN73BD7pg3aRd2Ls7QIFc2S-FuirUcB88ZOPG3cb3wlndvePUMKvBP3AqDmakPfSKdekaR-n9DEGvwUV3txrBV5pxj41zt-wVFWaVopanaZWgPmHzhtYmeyGdVSRerVv44z","Terrass ja puitfassaad","A terrace and timber facade","Терраса и деревянный фасад"),
 P("ALf8eb5xUo82yghsuwaCoIkYv5yisd5kOBtJ027VlRhEZxuAtv1Wa0yP3q-x1whaib-2I7Qf08KhQH_QQR8v0Pn3mzYYYfXjiNVzKbKIzlNM1rtfZdupyTmCRO3yGy4sdf2Tqk5lcGkftZFta2BT","Pruun puitmaja","A brown timber house","Коричневый деревянный дом"),
 P("ALf8eb4R9AlhGJjm0f6RxHphsi1r8A0x3KpiiFMX3R-CsMXIbPJiQny9s9iVPGuNVC4a2cIhxpgkcppVAGwU9cU8eoVbkiy7nnhRN258W_2XO5UErDIgecwAGAmmdfwBZHvBP6EEyB6awC9mbQyi","Maja tellingutes","A house in scaffolding","Дом в лесах"),
 P("ALf8eb5Kq5mpEqaQtLhtzKaX1O-dTPgT6d1hRIejbAWtMlIG_ZsVOI_BLQ2euQAoQvSdwjLlrjq8FuA5kqDiSWiEYrcPDx2JjNVI8hTkL_AwXItkV3T14_rqvZVyfFi0wlJJsN6VM4hc2fpLUSku","Eramu ehituse ajal","A house under construction","Дом во время строительства"),
 P("ALf8eb42Ec0eh-dap_ldTQbVXvPjsOncZ66zAnw-H2TUXWwKQk6cOoDA0CryT1FgrYFthG3JmY00UQkIIAShBhPUedXu-Sb5acxUeVD7z696f3Aj_BKE9vvLHzIKFZAKtlKbe6btbli9GwLASvxa","Pala päästekomando depoo objekt","The Pala fire station site","Стройка депо спасательной команды Пала")])

add("terrassi-ehitus","Terrassi Ehitus","+372 512 4464","Ravila tn 48, 50408 Tartu",A("Tartus ja Tartumaal","in Tartu and Tartu County","в Тарту и Тартумаа"),E917,wk(9,17),["#9a4a16","#d97706","#231710"],[
 ("Puitterrass","Terrass koos aluse, laudise ja servadega.","Timber terrace","A terrace with base, boards and edging.","Деревянная терраса","Терраса с основанием, доской и краями.","1900",*D(3,7)),
 ("Terrass ümber maja","Mitmest küljest terrass, ka kaldus krundile.","Wrap-around terrace","A terrace on several sides, also on a slope.","Терраса вокруг дома","Терраса с нескольких сторон, и на склоне.","3900",*W(1,2)),
 ("Trepid ja astmed","Laiad astmed ja trepid terrassi külge.","Steps and stairs","Wide steps and stairs joined to the terrace.","Ступени и лестницы","Широкие ступени и лестницы к террасе.","490",*D(1,3)),
 ("Vana terrassi uuendamine","Pehkinud laudade vahetus ja tugevdamine.","Terrace repair","Rotten boards replaced and the base made solid.","Ремонт старой террасы","Замена гнилых досок и усиление основания.","690",*D(2,4)),
 ("Õlitamine ja hooldus","Puhastus ja õlitamine, et puit kestaks.","Oiling and care","Cleaning and oiling so the wood lasts.","Масло и уход","Очистка и масло, чтобы дерево служило дольше.","290",*D(1,2)),
 ("Piirded ja varjualused","Piirded, varjualused ja aiaehitised.","Railings and shelters","Railings, shelters and garden structures.","Ограждения и навесы","Ограждения, навесы и садовые постройки.","890",*D(2,6))],
 A("Puitterrassid Tartus ja Tartumaal. Vali töö, vaata hinda ja broneeri tasuta ülevaatus.","Timber terraces in Tartu and Tartu County. Pick a job, see the price and book a free visit.","Деревянные террасы в Тарту и Тартумаа. Выберите работу, посмотрите цену и запишитесь на осмотр."),
 A("Terrass, mis on suveks valmis","A terrace that's ready for summer","Терраса, готовая к лету"),
 sizes=A(["Kuni 20 m²","20–40 m²","Üle 40 m²"],["Up to 20 m²","20–40 m²","Over 40 m²"],["До 20 м²","20–40 м²","Более 40 м²"]),
 photos=[P("ALf8eb76x1hHXboSHbIIOehLcrr8De8qLEU3tsJJW1_C5e6sZoRWLkAE0ENUeRFvNCfaoRgn6fcONGVZ_l6XadXUEkWwJ-cCJNJp6PWfValwN6UR_GstlqcVVls8xYZswCK0uddYiVM9","Terrass palkmaja ees","A terrace in front of a log house","Терраса перед деревянным домом"),
 P("ALf8eb4mcjqRH0k-Co4apQ9yf4j2ZiNGs355ncXIBe7sN_dHVYdDL2gjkFyTCoOUW1dH8U1YU2MpixQNhgjAnJMtePM8fGX6WD5nr6Z95y_rfrWlcuUtCgnvEx1MLsQyrs6FdQhk_SIt","Astmetega terrass kollase maja taga","A stepped terrace behind a yellow house","Терраса со ступенями за жёлтым домом"),
 P("ALf8eb5O3BEIdgORWI2SPGPpeZaO4bdIXc8-raxuOGwjIllJnfau5_k9gzu4I56W2cnVp-dlY0KEKX5INvfmn4eGtl3XX79ZAvOdok69tshKYbjCTxuJjj12VChMiPYx1Wdaxh2gtDg","Terrass ümber palkmaja","A terrace around a log house","Терраса вокруг деревянного дома"),
 P("ALf8eb6whUp4XsIOJfeXbwdTbyWH7sicGmqxtbrG-OFJg4uVENWa3FSGD-VcNYcAVqp7W1IiPXCwAsa1Jx4yueLuqBKskioBS_xHbOQwcaumsvjHOF9fbOsNPgjnPacLR1wpG79JfPA","Postidel terrass maja küljel","A raised terrace at the side of the house","Терраса на опорах сбоку дома"),
 P("ALf8eb4ktBDdqTFrojWX98e815dzNi8s6jY16QQn-f4DyrdBrWf1scFcerRAM3CKdg6aoYLkuzs9IqZXrYW9-uOTyIK0iOBBIPyFOSszbghZAWB_Z1pc8IvNRE4bLSHJY4RuCTqye_YqXA","Terrass kaldus krundil","A terrace on sloping ground","Терраса на склоне")])

add("plaatija","Plaatija.ee","+372 5560 0877","Nurme tn 42, 50304 Tartu",A("Tartus ja Lõuna-Eestis","in Tartu and South Estonia","в Тарту и Южной Эстонии"),E917,wk(9,17),["#2f5d50","#4d8b79","#14231f"],[
 ("Põrandate plaatimine","Põranda ettevalmistus, plaatimine ja vuukimine.","Floor tiling","Floor preparation, tiling and grouting.","Плитка на пол","Подготовка пола, укладка и затирка.","590",*D(2,5)),
 ("Seinte plaatimine","Köök, vannituba ja dušinurk, ka mustriga plaat.","Wall tiling","Kitchen, bathroom and shower, patterned tiles too.","Плитка на стены","Кухня, ванная и душ, также узорная плитка.","490",*D(2,5)),
 ("Looduskivi paigaldus","Teerajad, terrassid ja põrandad looduskivist.","Natural stone","Paths, terraces and floors in natural stone.","Натуральный камень","Дорожки, террасы и полы из натурального камня.","990",*W(1,2)),
 ("Vannitoa ehitus","Hüdroisolatsioon, plaatimine ja viimistlus.","Bathrooms","Waterproofing, tiling and finishing.","Ванные комнаты","Гидроизоляция, плитка и отделка.","2900",*W(2,3)),
 ("Sauna ehitus","Leiliruum ja pesuruum ühe meeskonnaga.","Saunas","Steam room and washroom by one team.","Сауны","Парная и душевая одной командой.","3900",*W(2,4)),
 ("Viimistlustööd","Pahteldus, värvimine ja lõppviimistlus.","Finishing","Filling, painting and final finish.","Отделочные работы","Шпаклёвка, покраска и финишная отделка.","390",*D(2,6))],
 A("Plaatimistööd, looduskivi, vannitoad ja saunad Tartus ja Lõuna-Eestis.","Tiling, natural stone, bathrooms and saunas in Tartu and South Estonia.","Плитка, натуральный камень, ванные и сауны в Тарту и Южной Эстонии."),
 A("Plaat paigas, muster täpne","Every tile in line","Плитка ровно, узор точно"),email="kiri@plaatija.ee",rating=5.0,n=2,
 photos=[P("ALf8eb5YdvsZSB-7Evgli7udtP1wDFLpT2wQS-GpDBouq0y9NU5hA1Nn-ZQrg16WPSAidR77Advs96TjOhDRptmkP-Y80YDryp-2D5NGGJPkED6dTitrzXy_YqBDzG0h42Yb3RAxTJTcng","Mustriga plaatpõrand esikus","A patterned tile floor in a hallway","Узорная плитка в прихожей"),
 P("ALf8eb7mTfWtpEO1ot6xLbtaBq8mealwlI1IHgvttXW54dhZkS3Yf7oxeKwIyBgQgHg47wKB6KdVgfI48hBPaJ5PbdAFwC24kiYIu1bJRamU9R7VNdPrhwUBXhEgol_YnNXxG9s62Zks","Looduskivist aiatee","A natural stone garden path","Садовая дорожка из камня"),
 P("ALf8eb4hXlSY0NX1BtEcORlVFBvJG64A9W1kyYq8c0qkm3mu8IzU2i12FcX-WB2w2tELZwc9Pi9iak9nTlyGHS4KN4HZJy-5oPLOzbO0153tLPf53mrj5pnwrsCW8qL0tinIsLc1fn8G","Reljeefse plaadiga dušinurk","A shower with textured tiles","Душ с рельефной плиткой"),
 P("ALf8eb7jldoA3uUUOAwh4k4e7KliTe_Sbq2NuZGk7D6wLUW7lTuhpfDNdhwgJElf5ACSjGrJdHltTtuuax7CfgWPxzO3CumxdzRSZOQzR42JdxtRXIp13y_sEjXChIBMTMpvExWmIwql1g","Esik plaatpõranda ja valgustatud trepiga","A hallway with tiled floor and lit stairs","Прихожая с плиткой и лестницей"),
 P("ALf8eb5p6coapj2QX7z-CzwWoLLVFVd_2pTkc5IB4GXSMTMls4fqQw7wVmPZzTHymY91f65VQmls7RPAY36Jds9ztmNPTipNgsVAoeJCqHN-QG6q7rZjU38LR6b3PwGHXNtXWpOBPVs","Heledast kivist terrass","A pale stone terrace","Терраса из светлого камня"),
 P("ALf8eb5mjFWjtch20njwmqYMhhI6NM_TKFF0KsTqPBXeEIngTjaLW1Yc_GbXaVpji486gBH9YpkiY8arWp2qx9Kt6SOuU_Z43-NQdGLIiySN-dAJEhE3N2KNzIM49A8crR9Ou20KgfE0jg","Kasvuhoone ümbrus looduskivist","Stonework around a greenhouse","Камень вокруг теплицы")])

add("pottser","Pottser OÜ","+372 5629 7521","Leevikese tn 2a, 50413 Tartu",A("Tartus ja Lõuna-Eestis","in Tartu and South Estonia","в Тарту и Южной Эстонии"),call,wk(9,17),["#b23a1e","#dc6b3f","#26130d"],[
 ("Ahju ehitus","Tellisahi või krohvitud ahi, sinu kodu järgi.","Heating stoves","A brick or plastered stove to suit your home.","Печи","Кирпичная или оштукатуренная печь под ваш дом.","2900",*W(1,2)),
 ("Kamina ehitus","Südamikuga kamin koos viimistlusega.","Fireplaces","A fireplace with insert, fully finished.","Камины","Камин с топкой и отделкой.","2500",*W(1,2)),
 ("Pliit ja soemüür","Puupliit soemüüri või lesoga.","Cookers and heating walls","A wood cooker with a heating wall or bench.","Плиты и тёплые стенки","Дровяная плита с тёплой стенкой или лежанкой.","1900",*W(1,2)),
 ("Korstnad","Uue korstna ladumine ja vana parandamine.","Chimneys","New chimneys built and old ones repaired.","Дымоходы","Кладка новых и ремонт старых дымоходов.","1500",*D(3,7)),
 ("Vana ahju taastamine","Ümarahjud, vuugid, uksed ja siseosad.","Stove restoration","Round stoves, joints, doors and inner parts.","Восстановление печей","Круглые печи, швы, дверцы и внутренние части.","690",*D(2,5)),
 ("Remont ja tihendamine","Pragude parandus ja uste vahetus.","Repairs and sealing","Cracks repaired and doors replaced.","Ремонт","Заделка трещин и замена дверец.","190",*D(1,2))],
 A("Ahjud, kaminad, pliidid ja korstnad Tartus ja Lõuna-Eestis.","Stoves, fireplaces, wood cookers and chimneys in Tartu and South Estonia.","Печи, камины, плиты и дымоходы в Тарту и Южной Эстонии."),
 A("Soe kodu algab ahjust","A warm home starts with the stove","Тёплый дом начинается с печи"),short="Pottser",sizes=BIG,
 photos=[P("ALf8eb7yQeZSchtVe2OVzDziPDfo1WfNaXiA6lRnZRp_V2HW089NiQV0YAtyIAnaoprGNFa8rSmuHOJO-kAoFJsAQdqU2ZmB1lVR6gI90LpHs4QvhJEMNALYWobl2MH9cNrpUn5ynEZ3zA","Tellisahi ja soojapink palkmajas","A brick stove and warm bench in a log house","Кирпичная печь и лежанка в деревянном доме"),
 P("ALf8eb74v-_YLcpijecZruJ1lLqeXiLkLajnUqvdFGw_OYNaC1t342nE2dPKQkea4Wv9wILWregJMuvxOSsbouZQ8pzcXDP7Jr_IUnqghGGYL7gD6PO0JVBEtSWNVkM6vJ4CHJaaHCKkCw","Krohvitud ahi, tuli sees","A plastered stove with the fire lit","Оштукатуренная печь с огнём"),
 P("ALf8eb5wVuvjh1LGDN_zaVzkuPzux_suHtDJk8SG-_Hl2YdeYtGSj2goDHZ45A9uHrsvaZNrCIJKGuUsn01RbOC0mM3v9sv3UGLLFIf1-B3WIOmKmuMJkAkk1ColFyCuYSUqFHfH8IKj0w","Valge nurgakamin","A white corner fireplace","Белый угловой камин"),
 P("ALf8eb5A4Jm83u9w543d1Sf6DjPPUnRBEtrrEryiTAMQelM8gDO3O323F0V-JFNoa5RJrtRZ2H6RAZI-MA0v8X_3fy6M9hiwvb39WTZXnw0uObtLstiF4VhoAQLElrEo0UjBS0_ZC2zZ","Tellistest puupliit soemüüriga","A brick wood cooker with heating wall","Кирпичная плита с тёплой стенкой"),
 P("ALf8eb7HDPpbndaqjM9bFePG7zUZAeGX62WnWyJm-EYm_pXdvazr9NhNmgkbjS5kNqRlJv7_4FSwuLsp4QkcYakKocYQIPbiZZWNYVf0wuRzgAh6T8QOXvDKVDeFtgpF5uhTmOijv4sa","Uus tellistest korsten","A new brick chimney","Новый кирпичный дымоход"),
 P("ALf8eb53L99AE3ibWZTgygR3RkoiX4vGe2etiRDFucn_-8TfkO_r-lu_cjCZ8iuVxHhCiS7Z649pPe08FmGaDnt8_gWykZ4NVg7LnufYgZJpmFE2nPWrXkQJnF1vAmALvyZdSGSKjlgGSw","Valge ümarahi","A white round stove","Белая круглая печь"),
 P("ALf8eb7Mi9KnS2HinWwD3WzKaTnVYcWz2SViNOI6vJoUL5c1l52IVo4xTiwr04dquUYr3VB9tg2dUQfPRZ4KGyLdHjvDJHhUXFvOBI-Z_airqUuJTjh01H4V3FcoARfJWxmytmePpNM","Punasest tellisest ahi","A red brick stove","Печь из красного кирпича")])

ROOF=[S("1763665814538-8ba04597286c","Katusekivide paigaldus","Laying roof tiles","Укладка черепицы"),S("1779941373840-a93f6e0d5db0","Valtsplekk-katus","A standing seam metal roof","Фальцевая крыша"),S("1534073804884-d80017c6a5ba","Kivikatus","A tiled roof","Черепичная крыша"),S("1635424824849-1b09bdcc55b1","Töö katusel turvaköiega","Roof work with a safety rope","Работа на крыше со страховкой"),S("1672269012288-3a4b18eb949e","Roheline plekk-katus","A green metal roof","Зелёная металлическая крыша"),S("1678694180534-974017792a3e","Tume katus päikese käes","A dark roof in the sun","Тёмная крыша на солнце")]
PAINT=[S("1562259949-e8e7689d7828","Seina värvimine rulliga","Painting a wall with a roller","Покраска стены валиком"),S("1554995207-c18c203602cb","Värvitud elutuba","A painted living room","Покрашенная гостиная"),S("1768839725085-829e6ac7ac26","Seina pahteldamine","Filling a wall","Шпаклёвка стены"),S("1693985120993-e9b203ce7631","Valge värvi pealekandmine","Applying white paint","Нанесение белой краски"),S("1613844044163-1ad2f2d0b152","Fassaadi värvimine","Painting a facade","Покраска фасада"),S("1599619585752-c3edb42a414c","Värvirull ja värv","A paint roller and paint","Валик и краска")]
GEN=[S("1587582423116-ec07293f0395","Puitkarkassi ehitus","Building a timber frame","Строительство каркаса"),S("1785585508606-36e0b82f4887","Puitkarkass","A timber frame","Деревянный каркас"),S("1763665814538-8ba04597286c","Katuse ehitus","Building a roof","Строительство крыши"),S("1508450859948-4e04fabaa4ea","Ärihoone ehitus","A commercial building under construction","Строительство коммерческого здания"),S("1768839725085-829e6ac7ac26","Seina krohvimine","Plastering a wall","Штукатурка стены"),S("1532348260545-b021ade9c70d","Puidu mõõtmine ja kinnitamine","Measuring and fixing timber","Разметка и крепление дерева")]
GENSVC=[
 ("Vundamendid ja betoonitööd","Lint- ja plaatvundamendid ning põrandad.","Foundations and concrete","Strip and slab foundations and floors.","Фундаменты и бетон","Ленточные и плитные фундаменты, полы.","3900",*W(1,3)),
 ("Hoone ehitus","Eramu või ärihoone vundamendist katuseni.","New buildings","A house or commercial building, foundation to roof.","Строительство зданий","Дом или коммерческое здание под крышу.","49000",*M(4,9)),
 ("Katusetööd","Uus katus või vana vahetus.","Roofing","A new roof or a replacement.","Кровельные работы","Новая крыша или замена старой.","5900",*W(1,3)),
 ("Fassaaditööd","Soojustus, laudis ja viimistlus.","Facades","Insulation, cladding and finishing.","Фасадные работы","Утепление, обшивка и отделка.","4900",*W(1,4)),
 ("Siseviimistlus","Seinad, laed ja põrandad.","Interior finishing","Walls, ceilings and floors.","Внутренняя отделка","Стены, потолки и полы.","1900",*W(1,4)),
 ("Renoveerimine","Vana maja või korteri täisremont.","Renovation","Full renovation of a house or flat.","Реновация","Полный ремонт дома или квартиры.","9900",*M(1,3))]
add("katusekass","Katusekass OÜ","+372 5866 6388","Keskuse tee 11, Himmaste, Põlvamaa",A("Põlvamaal ja Lõuna-Eestis","in Põlva County and South Estonia","в Пылвамаа и Южной Эстонии"),A("E–R 9–17","Mon–Fri 9–17","Пн–Пт 9–17"),wk(9,17),["#1f4e79","#3b82c4","#0f1c28"],[
 ("Katuse vahetus","Vana katuse eemaldus ja uus kate võtmed kätte.","Roof replacement","Old roof removed and a new one fitted, turnkey.","Замена крыши","Снятие старой и монтаж новой крыши под ключ.","5900",*W(1,3)),
 ("Plekk-katused","Valtsplekk ja profiilplekk koos liitekohtadega.","Metal roofs","Standing seam and profiled sheet, flashings included.","Металлические крыши","Фальц и профлист с примыканиями.","4900",*W(1,2)),
 ("Kivikatused","Katusekivide paigaldus ja vahetus.","Tiled roofs","Roof tiles laid and replaced.","Черепичные крыши","Укладка и замена черепицы.","6900",*W(1,3)),
 ("Katuse parandus","Lekete leidmine ja kiire parandus.","Roof repair","Finding leaks and fixing them fast.","Ремонт крыши","Поиск протечек и быстрый ремонт.","190",*D(1,3)),
 ("Vihmaveesüsteemid","Rennid, torud ja lumetõkked.","Gutters","Gutters, downpipes and snow guards.","Водостоки","Желоба, трубы и снегозадержатели.","490",*D(1,3)),
 ("Katuse soojustus","Aluskate, soojustus ja tuulutus.","Roof insulation","Underlay, insulation and ventilation.","Утепление крыши","Подкладка, утепление и вентиляция.","1900",*D(3,7))],
 A("Katusetööd Põlvamaal ja mujal Lõuna-Eestis: vahetus, parandus, plekk ja kivi.","Roofing in Põlva County and South Estonia: replacement, repair, metal and tile.","Кровельные работы в Пылвамаа и Южной Эстонии: замена, ремонт, металл и черепица."),
 A("Katus, mis peab vett","A roof that keeps water out","Крыша, которая не течёт"),short="Katusekass",rating=4.5,n=2,stock=ROOF,
 sizes=A(["Kuni 100 m²","100–200 m²","Üle 200 m²"],["Up to 100 m²","100–200 m²","Over 200 m²"],["До 100 м²","100–200 м²","Более 200 м²"]))
add("fassole","Fassole","+372 514 3553","Riia tn 130, Tartu",A("Tartus ja Tartumaal","in Tartu and Tartu County","в Тарту и Тартумаа"),A("E–R 8–18","Mon–Fri 8–18","Пн–Пт 8–18"),wk(8,18),["#1d4ed8","#60a5fa","#111827"],[
 ("Seinte ja lagede värvimine","Krunt ja kaks kihti värvi, põrandad kaetud.","Walls and ceilings","Primer and two coats, floors covered.","Покраска стен и потолков","Грунт и два слоя краски, полы укрыты.","290",*D(1,3)),
 ("Pahteldus ja lihvimine","Sirged ja siledad seinad enne värvi.","Filling and sanding","Straight, smooth walls before painting.","Шпаклёвка и шлифовка","Ровные и гладкие стены перед покраской.","390",*D(2,4)),
 ("Fassaadi värvimine","Pesu, krunt ja värv, puit või krohv.","Facade painting","Wash, primer and paint for timber or render.","Покраска фасада","Мойка, грунт и краска, дерево или штукатурка.","1900",*W(1,2)),
 ("Tapeedi paigaldus","Vana tapeedi eemaldus ja uue paigaldus.","Wallpapering","Old wallpaper removed and new hung.","Поклейка обоев","Снятие старых и поклейка новых обоев.","290",*D(1,3)),
 ("Uste ja akende värvimine","Lihvimine, krunt ja vastupidav värv.","Doors and windows","Sanding, primer and hard-wearing paint.","Покраска дверей и окон","Шлифовка, грунт и стойкая краска.","190",*D(1,3)),
 ("Korteri siseviimistlus","Kõik seinad ja laed korraga valmis.","Whole flat finishing","Every wall and ceiling done in one go.","Отделка квартиры","Все стены и потолки за один раз.","1900",*W(1,2))],
 A("Maalri- ja viimistlustööd Tartus ja Tartumaal. Vali töö, vaata hinda ja broneeri ülevaatus.","Painting and finishing in Tartu and Tartu County. Pick a job, see the price and book a visit.","Малярные и отделочные работы в Тарту и Тартумаа. Выберите работу и запишитесь на осмотр."),
 A("Puhas värv, sirged seinad","Clean paint, straight walls","Чистый цвет, ровные стены"),stock=PAINT)
add("tamex","Tamex OÜ","+372 5554 4248","Põlva",A("Põlvas ja Lõuna-Eestis","in Põlva and South Estonia","в Пылва и Южной Эстонии"),call,wk(9,17),["#334155","#64748b","#0f172a"],GENSVC,
 A("Üldehitus Põlvas ja Lõuna-Eestis: vundamendid, hooned, katused, fassaadid ja renoveerimine.","General building in Põlva and South Estonia: foundations, buildings, roofs, facades and renovation.","Общестроительные работы в Пылва и Южной Эстонии: фундаменты, здания, крыши, фасады и реновация."),
 A("Üldehitus algusest lõpuni","Building work, start to finish","Стройка от начала до конца"),short="Tamex",sizes=M2,rating=5.0,n=2,stock=GEN)
add("ehitustoode-grupp","Ehitustööde Grupp OÜ","+372 522 2181","Tallinna mnt 52, 65605 Võru",A("Võrus ja Võrumaal","in Võru and Võru County","в Выру и Вырумаа"),A("E–R ööpäev läbi","Mon–Fri, 24 hours","Пн–Пт круглосуточно"),wk(8,18),["#166534","#4ade80","#0b1f14"],GENSVC,
 A("Ehitustööd Võrus ja Võrumaal: vundamendist katuse ja siseviimistluseni.","Building work in Võru and Võru County, from foundation to roof and interior finishing.","Строительные работы в Выру и Вырумаа: от фундамента до крыши и отделки."),
 A("Kõik ehitustööd ühest kohast","All building work in one place","Все работы в одном месте"),short="Ehitustööde Grupp",sizes=M2,stock=[GEN[1],GEN[0],*GEN[2:]])
add("ruuderi","Ruuderi Ehitus OÜ","+372 521 8615","Vagula, Võrumaa",A("Võrumaal","in Võru County","в Вырумаа"),call,wk(9,17),["#a21c3a","#e11d48","#200b11"],None,
 A("Ehitus ja remont Võrumaal: värvimine, põrandad, vannitoad, köögid, fassaadid ja katused.","Building and renovation in Võru County: painting, floors, bathrooms, kitchens, facades and roofs.","Строительство и ремонт в Вырумаа: покраска, полы, ванные, кухни, фасады и крыши."),
 A("Remont ja ehitus Võrumaal","Renovation and building in Võru County","Ремонт и строительство в Вырумаа"),short="Ruuderi Ehitus",rating=5.0,n=5)
c["demos/maramaa/index.html"]["skipHolidays"]=True
json.dump(c,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
