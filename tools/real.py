import json
p='src/clients.json';c=json.load(open(p,encoding='utf-8'))
B='https://havenhue78-stack.github.io/detailing-template/img/'
G="https://lh3.googleusercontent.com/gps-cs-s/"
A=lambda e,n,r:{"et":e,"en":n,"ru":r}
L=lambda f,*a:{"src":B+f,"raw":True,"alt":A(*a)}
R=lambda n,t,st=5:{"name":n,"text":t,**({"stars":0} if st==0 else {})}
D=lambda k:c[f'demos/{k}/index.html']
wk={str(d):[9,18] for d in range(1,6)}
call=A("Helista ja lepi aeg kokku","Call to book a time","Позвоните и договоритесь о времени")
def real(k,**u): d=D(k);d.update(demo="real",theme="light");d.setdefault("email","");d.update(u)
# original review wording
D('fresh-detailing')['reviews']=[R("Aleksandr, Google","Отличный детейлинг, всем кто любит свою машину и чистоту обязательно стоит посетить это место. Я в восторге!)")]
D('autom')['reviews']=[R("Ангелина Тасимова, Google","Заказывала химчистку в этом салоне, осталась очень довольна, сделано все аккуратно, рекомендую."),R("Liza Obolensk, Google","На высшем уровне! Здоровский коллектив и приятная атмосфера"),R("vadim dmitriev, Google","Идеально делают свою работу")]
D('alex-wolf')['reviews']=[R("Artjom Droganov, Google","Hind vastab kvaliteedile. Soovitan!")]
D('jogeva-autopesula')['reviews']=[R("Terle Roondik-Sild, Google","Väga rahul teenusega! Autole tehti põhjalik välipesu ning tulemus ületas ootusi – mu valge auto nägi välja nagu uus! Kõik mustus ja pigiplekid olid põhjalikult eemaldatud ning vaha andis kauni tulemuse."),R("Koit Talve, Google","Korralik töö.")]
D('jogeva-autopesula')['address']="Pst tn 25a, Jõgeva"
D('lemo')['reviews']=[R("Denis Dudarev, Google","Fantastiline teenindus! Jäin teenusega väga rahule. Kohapeale jõudes sain väga põhjaliku ja põneva seletuse, kuidas ja mismoodi töö näeks välja. Soovitan soojalt külastamiseks!"),R("Boris Kirs, Google","Hea koht, kus autot sättida. Tippkvaliteet! Hea nõu! Sõbralik teenindus! Kiire töö! Mõistlik hind!"),R("Max Dolgin, Google","The job was finished ahead of schedule, and the prices were very fair. Highly recommended for professional, reliable car care in Tartu.")]
real('mkcarclean',style="racing",photos=[L('mk1.jpg',"Pestud must Audi","A washed black Audi","Чистый чёрный Audi"),L('mk2.jpg',"Mercedes vahuga pesuboksis","A Mercedes covered in foam","Mercedes в пене на мойке"),L('mk4.jpg',"Puhas Mercedes õhtupäikeses","A clean Mercedes in evening sun","Чистый Mercedes на закате"),L('mk3.jpg',"Puhastatud nahkistmed","Cleaned leather seats","Чистые кожаные сиденья"),L('mk5.jpg',"Puhas velg","A clean wheel","Чистый диск")])
real('g6',phone="+372 5656 0292",address="Gaasi tn 6, 48104 Põltsamaa",email="",hours=A("E–R 9–17","Mon–Fri 9–17","Пн–Пт 9–17"),open={str(d):[9,17] for d in range(1,6)},rating=4.8,ratingCount=5,style="emerald",
 reviews=[R("Allan Kärp, Google","Igati rahul. Auto läigib ja särab peale vahatamist.",0),R("Hannes Metsalu, Google","Väga asjalik koht! Soovitan. Töö on väga põhjalik ja korralik!",0),R("Jaana Luts, Google","Suurepärane töö, soovitan",0)],
 photos=[{"src":G+i,"alt":A(*a)} for i,a in [
 ("ALf8eb5DXSDp4Ey2kkieeOKNYh-9tt2STeDrDK70jrxR-codpMZeKq0hMvKuoxanfnHG1j_DcsoXgDsNOJ361YlY7aL9G3U0qNKT9IPguC39GCnEJ5-voVXe6YBAQUZ1BWmvJSFbey3zHw",("Vahatatud must auto","A waxed black car","Чёрный автомобиль после воска")),
 ("ALf8eb6NdJMbCitcL-Ji_NXF9_fKVB8ZzPolWQB6-FW-B71LodM2nmEJKDY5c25COoaxtHySo9F0xOlbKZQ5i7Q2yXwyu6E1BV-geeqaT9_oZW_hnEwXhNtJ4_6P3BevZXduN0K4I6mR8Q",("Puhas valge Audi","A clean white Audi","Чистый белый Audi")),
 ("ALf8eb48ujXwJhxQWpJwW2HxWEqhSdcoKCGzL_59V7ky0fSTDc7jeJudXvHZ6XsYS1BPT_tKl9Ud_vS72VF_b7yITBqWb5lQqMDqdOHMU6EYF-Q3zHfAmAb2dw5O3gzjDCqKXFBybyo8Bg",("Puhastatud salong","A cleaned interior","Чистый салон")),
 ("ALf8eb4ekBhm_0p__8vcDSsfC5HDAggPCiBtYAZFavLZVLwEXOUYdJAzOAqNWsYLB8ahlphAF-JXkGbfsR52y2ro7lD0PMULFjMwd0YUUt8hx0FBFyZ_MJvTNeA-0uNhgoju5VqaOxaSBQ",("Puhas velg","A clean wheel","Чистый диск")),
 ("ALf8eb69mDLUcNs3Eob7dttS12lYQiryFyChTe4hfBvXYoBsAEqh7ZMG5ZGPria738p0VuOhGU79vauSk8nTNy2tD6GBsSkc-Mj5VHlPjwKUMN7JCNAuLIKADF0-H3pSDrqy1wKkjn5b",("Pestud Škoda","A washed Skoda","Чистая Skoda")),
 ("ALf8eb4vHBeTutF6zR28oQYTGQoU-AhrekRFVsq_VDdwnB-AlHxchS9s-Z7xrp343eSo8wDBSuZ_M-I1e6Di14WVOs1_roAsJB8-tdqGEMIwRBksxMOgTqQb9jVPmZsD_EB7vtwia4rQ",("Läikiv must auto","A glossy black car","Блестящий чёрный автомобиль"))]])
real('sillpolish',phone="+372 5823 2344",address="Sarruse tn 8, 13816 Tallinn",email="sillpolish@gmail.com",hours=A("E–R 9–18","Mon–Fri 9–18","Пн–Пт 9–18"),open=wk,rating=5.0,ratingCount=6,paint=["#6a3fd6","#6a3fd6","#17151c"],
 lead=A("Poleerimine, keraamiline kaitse, PPF-kile ja salongi süvapuhastus Tallinnas. Vali teenus ja broneeri aeg.","Polishing, ceramic coating, PPF and deep interior cleaning in Tallinn. Pick a service and book a time.","Полировка, керамика, плёнка PPF и глубокая чистка салона в Таллинне. Выберите услугу и запишитесь."),
 reviews=[R("Mark Merimaa, Google","Suurepärane kogemus! Soovitan raudselt kõigile"),R("Vadim M, Google","Работа выполнена на высоком уровне! Цена и качество более чем достойные."),R("Dmytro Isaiev, Google","Очень приветливый хозяин, работа сделана лучшее ожидаемого. Машинка блестит! Всем советую!")],
 photos=[L('sp1.jpg',"Poleeritud must Volvo stuudios","A polished black Volvo in the studio","Чёрный Volvo после полировки"),L('sp2.jpg',"BMW X5 stuudio valguses","A BMW X5 under the studio lights","BMW X5 в студии"),L('sp3.jpg',"Hele nahksalong","A light leather interior","Светлый кожаный салон"),L('sp4.jpg',"Läikiv kapott ja esituli","Glossy bonnet and headlight","Блестящий капот и фара"),L('sp6.jpg',"Audi tagaistmed","Audi rear seats","Задние сиденья Audi"),L('sp5.jpg',"BMW X5 tagant","A BMW X5 from behind","BMW X5 сзади")])
ty=lambda e,n,r:{"et":[e,"Rataste vahetus, tasakaalustamine ja rehvirõhk.",45,"1 h"],"en":[n,"Wheel change, balancing and tyre pressure.",45,"1 h"],"ru":[r,"Замена колёс, балансировка и давление.",45,"1 ч"]}
T=ty("Rehvivahetus","Tyre change","Шиномонтаж")
real('skdetailing',phone="+372 5559 9718",address="Käo tee, 61006 Elva",email="skdetailing@mail.ee",hours=call,rating=5.0,ratingCount=1,paint=["#d1a432","#d1a432","#16140f"],addSvc=T,takes=[1,2,3,6,9,9,1],
 lead=A("Auto sise- ja välipuhastus, keemiline puhastus ning rehvivahetus ühest kohast, Elva lähedal.","Interior and exterior cleaning, deep cleaning and tyre changes in one place, near Elva.","Чистка салона и кузова, химчистка и шиномонтаж в одном месте, рядом с Элвой."),
 ba=[{"b":B+"skL-b.jpg","a":B+"skL-a.jpg","alt":A("Audi esituli","Audi headlight","Фара Audi")},{"b":B+"skS-b.jpg","a":B+"skS-a.jpg","tall":True,"alt":A("tagaiste ja matid","rear seat and mats","заднее сиденье и коврики")}],
 photos=[L('sk1.jpg',"Pestud Tesla","A washed Tesla","Чистая Tesla"),L('sk4.jpg',"Oranž Dacia Duster","An orange Dacia Duster","Оранжевый Dacia Duster"),L('sk2.jpg',"Puhastatud Škoda salong","A cleaned Skoda interior","Чистый салон Skoda"),L('sk3.jpg',"Poleeritud punane Audi","A polished red Audi","Красный Audi после полировки"),L('sk5.jpg',"Dusteri salong pärast puhastust","The Duster interior after cleaning","Салон Duster после чистки")])
S=[["Exterior detailing","Kontaktivaba pesu, rataste- ja kontaktpesu, vedel vaha, kuivatus ja rehvide läigestus.","Touchless wash, wheels, contact wash, liquid wax, drying and tyre shine.","Бесконтактная и контактная мойка, диски, жидкий воск, сушка, чернение шин.",[30,35,45],"Exterior detailing","Мойка кузова"],
["Interior detailing","Salongi ja pagasiruumi tolmuimemine, armatuuri ja konsooli märgpuhastus, aknad.","Vacuuming of cabin and boot, wet clean of dashboard and console, windows.","Пылесос салона и багажника, влажная чистка панели и консоли, стёкла.",[30,35,45],"Interior detailing","Уборка салона"],
["Seest ja väljast","Exterior ja Interior detailing koos.","Exterior and interior detailing together.","Кузов и салон вместе.",[60,70,90],"Inside and out","Кузов и салон"],
["Salongi keemiline puhastus","Istmed, vaibad ja pinnad märgpesuga, plekkide eemaldus, kuivatamine.","Seats, carpets and surfaces wet cleaned, stains removed, dried.","Сиденья, ковры и поверхности, удаление пятен, сушка.",[170,190,250],"Deep interior clean","Химчистка салона"],
["Poleerimine","Eemaldab nähtavad kriimud ja tuhmunud pinna, taastab sügava läike.","Removes visible scratches and dullness, restores deep gloss.","Убирает видимые царапины и матовость, возвращает блеск.",[350,400,450],"Polishing","Полировка"],
["Keraamika","Sügav poleerimine ja keraamilise kaitsekihi pealekandmine.","Deep polish plus a ceramic protective layer.","Глубокая полировка и керамическое покрытие.",[550,600,650],"Ceramic coating","Керамика"]]
real('axdetailing',phone="+372 5683 5507",address="Kesk tn 6a, 68203 Valga",email="axdetaill@gmail.com",hours=call,paint=["#1f6fb2","#1f6fb2","#111519"],
 svc={"et":[[r[0],r[1],r[4],""] for r in S],"en":[[r[5],r[2],r[4],""] for r in S],"ru":[[r[6],r[3],r[4],""] for r in S]},
 priceNote=A("Hinnad on AXdetailingu enda hinnakirjast. Lõplik hind sõltub auto suurusest ja määrdumisest.","Prices are from AXdetailing's own price list. The final price depends on size and how dirty the car is.","Цены из прайс-листа AXdetailing. Итог зависит от размера и загрязнения машины."),
 lead=A("Autode detailing Valgas: puhastus, poleerimine, keraamika, mootori- ja põhjapesu.","Car detailing in Valga: cleaning, polishing, ceramic, engine and underbody wash.","Детейлинг в Валге: чистка, полировка, керамика, мойка двигателя и днища."))
real('valissa',phone="+372 5825 5257",address="Raudtee tn 3, 20103 Narva",email="",hours=A("E–R 10–18","Mon–Fri 10–18","Пн–Пт 10–18"),open={str(d):[10,18] for d in range(1,6)},rating=5.0,ratingCount=3,paint=["#0b6cad","#0b6cad","#0e2536"],
 reviews=[R("Maria Nikitina, Google","Лучшая автомойка в Нарве, цены супер")])
real('superstiil',phone="+372 5630 4000",address="Kangelaste prospekt 8c, 20603 Narva",email="",hours=A("E–P 9–19","Mon–Sun 9–19","Пн–Вс 9–19"),open={str(d):[9,19] for d in range(7)},rating=4.4,ratingCount=14,paint=["#c2410c","#c2410c","#1c1917"],addSvc=T,takes=[1,2,3,6,9,9,1],
 lead=A("Autopesula, salongi keemiline puhastus ja rehvitööd Narvas. Vali teenus ja broneeri aeg.","Car wash, deep interior cleaning and tyre work in Narva. Pick a service and book a time.","Автомойка, химчистка салона и шиномонтаж в Нарве. Выберите услугу и запишитесь."),
 reviews=[R("Anastassia Katkova, Google","Заказывала химчистку салона после лета, всё сделали быстро, качественно, машина как новая, и недорого, лучшая цена в городе на мой взгляд, спасибо, приеду еще!",0)])
D('fresh-detailing')['style']='gold'
D('superstiil').pop('photos',None)
json.dump(c,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
