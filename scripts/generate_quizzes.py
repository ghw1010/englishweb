import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUTPUT_DIR = r"c:\Agy\出題高手"

QUIZ_TITLE = "國中歷史二上 第 5 課〈西力衝擊下的晚清變革〉隨堂測驗卷"

TF_QUESTIONS = [
    {
        "id": 1,
        "type": "基礎",
        "question": "乾隆年間，清廷為方便管理來華貿易的外商，將對外通商口岸限定在廣州一地；後來英國曾遣使交涉通商問題，卻因天朝體制觀念與跪拜禮儀衝突而無成果。",
        "answer": "O",
        "hint1": "回想 5-1 一開始「廣州貿易與中英衝突」的時代背景與馬加爾尼使節團的遭遇。",
        "hint2": "清廷當時僅開放廣州一口通商，並要求外使行跪拜禮，雙方觀念落差導致交涉失敗。",
        "explanation": "正確（O）。乾隆年間清廷將通商口岸限於廣州，英國為改善貿易失衡曾遣馬加爾尼使節團來華交涉，卻因中國天朝體制觀念與跪拜禮儀衝突而無成果。（課本 P.114）",
    },
    {
        "id": 2,
        "type": "基礎",
        "question": "《南京條約》簽訂後，各國在中國陸續取得「領事裁判權」，指的是外國政府必須與中國政府協商，才能訂定外國貨物進口的稅率，進而破壞中國關稅自主權。",
        "answer": "X",
        "hint1": "仔細對照「領事裁判權」與「協定關稅」這兩個名詞的定義。",
        "hint2": "題幹描述的是與「關稅稅率」相關的權利，領事裁判權處理的則是外國僑民在中國犯罪的「司法管轄」問題。",
        "explanation": "錯誤（X）。題幹所描述的是「協定關稅」（影響中國關稅自主權）。「領事裁判權」是指外國僑民在中國犯罪時，不受中國法律管束，而由該國領事根據該國法律處理，破壞中國司法獨立與完整。（課本 P.115）",
    },
    {
        "id": 3,
        "type": "基礎",
        "question": "自強運動期間，清廷的現代化建設大多鄰近開港通商之處，例如沈葆楨與劉銘傳在臺灣推動的建設，也屬於自強運動的一部分。",
        "answer": "O",
        "hint1": "想想為何自強運動的學堂、兵工廠或礦業多分布於沿海與沿江城市。",
        "hint2": "通商口岸較易接觸西方事物，臺灣當時也因開港通商而由沈葆楨、劉銘傳推動近代化建設。",
        "explanation": "正確（O）。通商口岸較易接觸西方事物，因此自強運動的建設大多鄰近開港通商之處；沈葆楨與劉銘傳在臺灣的建設，也屬於自強運動的一部分。（課本 P.116）",
    },
    {
        "id": 4,
        "type": "應用",
        "question": "戊戌變法（又稱「百日維新」）失敗後，慈禧太后發動戊戌政變並軟禁光緒皇帝，將所有新政全數廢除，包括京師大學堂也未能保留。",
        "answer": "X",
        "hint1": "回顧戊戌政變後新政的存廢情況，有沒有哪一項教育改革被保留下來？",
        "hint2": "戊戌變法雖僅維持一百天左右，但有一所代表革新教育的高等學府在新政廢除時獲得保留。",
        "explanation": "錯誤（X）。慈禧太后聯合守舊派大臣發動戊戌政變後，軟禁光緒皇帝，參與變法者多被殺害或逃亡；「除京師大學堂外」，其餘新政才遭廢除。（課本 P.118）",
    },
    {
        "id": 5,
        "type": "基礎",
        "question": "庚子後新政期間，慈禧太后為收攬人心，廢除了實行千餘年的科舉制度，並推動新式教育，培養新知識分子。",
        "answer": "O",
        "hint1": "區分「戊戌變法」與八國聯軍後的「庚子後新政」在教育制度上的重大變革。",
        "hint2": "八國聯軍結束後，慈禧太后態度轉變，推動庚子後新政，正式終結了延續千餘年的科舉考試。",
        "explanation": "正確（O）。八國聯軍結束後，慈禧太后為收攬人心推動庚子後新政，廢除實行千餘年的科舉制度，並推動新式教育，培養出一批新知識分子。（課本 P.119）",
    },
]

MC_QUESTIONS = [
    {
        "id": 6,
        "type": "基礎",
        "question": "道光年間，清廷因鴉片造成白銀外流與人民健康受損，派遣哪位官員前往廣州查禁鴉片，結果卻成為英國出兵發動鴉片戰爭的藉口？",
        "options": ["李鴻章", "林則徐", "沈葆楨", "康有為"],
        "answerIndex": 1,
        "hint1": "注意時間點為「道光年間」且地點在「廣州」。",
        "hint2": "這位欽差大臣在廣州查禁鴉片，使英商蒙受巨大損失，英國遂藉此出兵。",
        "explanation": "答案為 (B) 林則徐。道光皇帝派遣林則徐前往廣州查禁鴉片，英商損失慘重，英國藉此於道光 20 年（西元 1840 年）出兵發動鴉片戰爭。（課本 P.114–115）",
    },
    {
        "id": 7,
        "type": "基礎",
        "question": "下列哪一項權利讓外國人在中國通商口岸劃定區域居住與經商，且在該區域內不受中國政府管轄，有如「國中之國」，破壞中國領土主權的完整？",
        "options": ["租界", "領事裁判權", "協定關稅", "片面最惠國待遇"],
        "answerIndex": 0,
        "hint1": "抓住關鍵字：「劃定區域居住或經商」、「國中之國」、「破壞領土主權」。",
        "hint2": "這是屬於土地與行政管轄層面的特權，而非關稅或單純的司法審判。",
        "explanation": "答案為 (A) 租界。各國可在中國通商口岸劃定區域供僑民居住或經商，在租界內外國人不受中國政府管轄，有如「國中之國」，破壞中國領土主權的完整。（課本 P.115）",
    },
    {
        "id": 8,
        "type": "基礎",
        "question": "鴉片戰爭後，英國希望透過修約達成全面開放通商卻遭清廷拒絕，於是在 1850 年代聯合哪一個國家發動聯軍，迫使清廷開放內地通商口岸？",
        "options": ["俄國", "德國", "美國", "法國"],
        "answerIndex": 3,
        "hint1": "回想 1857～1860 年間攻打中國的聯軍名稱。",
        "hint2": "這場戰役史稱「英法聯軍」，簽訂《天津條約》與《北京條約》。",
        "explanation": "答案為 (D) 法國。1850 年代英國聯合法國派兵東來，史稱「英法聯軍」，清廷被迫簽約開放內地通商口岸，列強勢力由沿海深入內地。（課本 P.115）",
    },
    {
        "id": 9,
        "type": "應用",
        "question": "西元 1861 年（咸豐 10 年），清廷設立「總理各國事務衙門」，並在匾額題字「中外禔福」，期盼對外交涉能平安無事。該機構的設立主要象徵中國出現何種轉變？",
        "options": [
            "徹底放棄天朝體制並成立責任內閣",
            "開始專責統籌外交事務，逐漸邁入現代外交體系",
            "正式將所有通商口岸收回自辦",
            "全面廢除不平等條約中的領事裁判權",
        ],
        "answerIndex": 1,
        "hint1": "思考清廷為何在英法聯軍之後，特意成立一個負責與「各國」交涉的專責衙門。",
        "hint2": "過去中國視外國為藩屬，缺乏對等外交機構；總理各國事務衙門負責推動與執行外交事務。",
        "explanation": "答案為 (B)。英法聯軍期間負責交涉的官員體認到西方船堅炮利，咸豐 10 年設立總理各國事務衙門統籌外交事務，顯示中國逐漸邁入現代的外交體系之中。（課本 P.116）",
    },
    {
        "id": 10,
        "type": "應用",
        "question": "自強運動雖然培養了一批外交與科技新人才，但整體改革成效有限。下列何者「並非」造成自強運動成效有限的主要原因？",
        "options": [
            "領導者缺乏通盤的改革規畫",
            "地方官員各自為政",
            "守舊派人士的反對",
            "日俄戰爭爆發導致經費中斷",
        ],
        "answerIndex": 3,
        "hint1": "先檢視課本分析自強運動失敗的三個內部原因，再比對各選項的時代順序。",
        "hint2": "自強運動始於 1860 年代，在甲午戰爭（1894–1895 年）後宣告挫敗；「日俄戰爭」則是更晚的事件。",
        "explanation": "答案為 (D)。自強運動成效有限的主因包括：領導者缺乏通盤改革規畫、地方官員各自為政、加上守舊派人士反對。日俄戰爭發生於西元 1904～1905 年，與自強運動時期不符。（課本 P.116、P.119）",
    },
    {
        "id": 11,
        "type": "應用",
        "question": "西元 1895 年中日簽訂《馬關條約》，對中國經濟與社會造成劇烈衝擊。下列關於該條約內容與影響的敘述，何者正確？",
        "options": [
            "清廷被迫開放廣州、上海等五處為通商口岸",
            "清廷允許日人在各通商口岸設廠製造商品，使民生經濟受嚴重衝擊",
            "清廷承認琉球獨立，並將香港割讓給日本",
            "條約簽訂後，俄、德、法三國聯手協助中國收回臺灣與澎湖",
        ],
        "answerIndex": 1,
        "hint1": "逐一過濾《南京條約》與《馬關條約》的條款差異，特別注意割讓土地與經濟特權。",
        "hint2": "《馬關條約》承認「朝鮮」自主、割讓「臺、澎」與「遼東半島」（後三國干涉還遼贖回遼東半島），且允許日人設廠製造。",
        "explanation": "答案為 (B)。《馬關條約》內容包含承認朝鮮自主、割讓臺澎地區，並允許日人在各通商口岸設廠製造商品，使民生經濟受到嚴重衝擊。「五口通商與割讓香港」屬於《南京條約》；「三國干涉還遼」贖回的是遼東半島，並非臺灣。（課本 P.117、P.120）",
    },
    {
        "id": 12,
        "type": "基礎",
        "question": "光緒 26 年（西元 1900 年），山東一帶的民間組織高舉「扶清滅洋」口號，在北京燒教堂、殺害傳教士與外國公使，最終引發八國聯軍攻陷北京，清廷被迫簽訂哪一項條約？",
        "options": ["《南京條約》", "《天津條約》", "《馬關條約》", "《辛丑和約》"],
        "answerIndex": 3,
        "hint1": "依據「西元 1900 年」、「扶清滅洋」、「八國聯軍」找出隔年簽訂的條約名稱。",
        "hint2": "1900 年為庚子年，1901 年為辛丑年，該條約造成中國國防及財政上的重大損失。",
        "explanation": "答案為 (D) 《辛丑和約》。光緒 26 年（庚子年）源起於山東的義和團打著「扶清滅洋」口號，引發八國聯軍攻陷北京，清廷於西元 1901 年被迫簽訂《辛丑和約》。（課本 P.119）",
    },
    {
        "id": 13,
        "type": "應用",
        "question": "歷史課堂上整理「清末立憲運動」的因果流程：「【甲】刺激中國朝野認為君主立憲優於君主專制 → 清廷派大臣出國考察憲政並下詔預備立憲 → 【乙】讓立憲派大失所望，轉而支持革命運動。」上述【甲】與【乙】分別應填入何者？",
        "options": [
            "甲：鴉片戰爭；乙：百日維新",
            "甲：日俄戰爭；乙：皇族內閣",
            "甲：甲午戰爭；乙：戊戌政變",
            "甲：八國聯軍；乙：庚子後新政",
        ],
        "answerIndex": 1,
        "hint1": "先找出哪一場戰爭的結果讓中國人認為「君主立憲」優於「君主專制」。",
        "hint2": "日本（君主立憲）擊敗俄國（君主專制）刺激清廷預備立憲；但後來成立的責任內閣多為滿族親貴，遭到譏諷。",
        "explanation": "答案為 (B)。光緒 30 年（1904 年）日俄戰爭日本獲勝，中國朝野認為證明了日本君主立憲優於俄國君主專制，因而鼓吹立憲；但清廷成立的責任內閣閣員多為滿族親貴，被譏為「皇族內閣」，令立憲派大失所望而轉向支持革命。（課本 P.119）",
    },
    {
        "id": 14,
        "type": "應用",
        "question": "西元 1894 年朝鮮爆發「東學黨事件」，由「綠豆將軍」全琫準率領農民起義，高喊「輔國安民，誓死戰鬥」。當時朝鮮政府向清朝求援，但情勢卻演變成中日甲午戰爭，其關鍵原因為何？",
        "options": [
            "東學農民軍主動進攻日本東京並俘虜天皇",
            "清廷拒絕派兵協助朝鮮，使日本獨自占領朝鮮",
            "日本先一步派兵抵達朝鮮，且在亂平後拒絕撤兵並進攻朝鮮王宮",
            "俄國與法國聯合出兵朝鮮，迫使中日兩國共同對俄宣戰",
        ],
        "answerIndex": 2,
        "hint1": "回憶東學農民軍與朝鮮政府簽下和約後，中、日兩國原本應該怎麼做？",
        "hint2": "日本以保護僑民為藉口搶先出兵，在亂事告一段落後卻不撤兵，反而採取軍事行動控制朝鮮政權。",
        "explanation": "答案為 (C)。東學黨事件發生後，朝鮮向清朝求救，但日本先中國一步派兵抵達朝鮮；東學農民軍不久便與政府簽和約，日本卻拒絕撤退，反而進攻朝鮮王宮、俘虜國王建立新政權，不久中日便正式宣戰。（課本 P.117、P.121）",
    },
]

GROUP_1_PASSAGE = (
    "【題組一】請閱讀下列兩則資料後，回答第 15～17 題：\n"
    "● 資料甲（中英三角貿易與鴉片輸入統計）：十九世紀初，英國向中國購買大量茶葉、絲綢、瓷器，"
    "但英國工業製品與棉織品在中國銷路有限，造成白銀大量流入中國。為平衡貿易，英商從印度走私鴉片輸往中國，"
    "使白銀改由中國流向印度，再流回英國。據統計，英商販賣至中國的鴉片數量：西元 1799 年（嘉慶 4 年）為 4,113 箱，"
    "1823 年（道光 3 年）增至 7,773 箱，1839 年（道光 19 年）更暴增至 40,200 箱。\n"
    "● 資料乙（甲午戰後中國的危機與轉機）：西元 1895 年清廷在甲午戰爭戰敗後，列強加速侵略中國。"
    "《馬關條約》原訂割讓遼東半島，經俄、德、法三國聯合干預，迫使日本同意中國以三千萬兩白銀贖回。"
    "隨後俄國藉口「干涉還遼有功」要求租借東北，刺激各國紛紛在中國租借港灣及劃分勢力範圍"
    "（如德國租借膠州灣，將勢力範圍擴張至山東地區）。直到後來美國提出某項政策，主張尊重中國主權與領土完整，"
    "才使中國免於遭到列強瓜分。"
)

GROUP_1_QUESTIONS = [
    {
        "id": 15,
        "type": "素養",
        "question": "根據資料甲，下列關於十九世紀初「中英三角貿易」的敘述，何者正確？",
        "options": [
            "英國主要透過大量出口棉織品到中國，成功逆轉貿易逆差",
            "鴉片輸入中國的數量在 1799 年至 1839 年間呈現大幅下降趨勢",
            "英商從印度輸往中國的鴉片，導致中國白銀大量外流",
            "印度在三角貿易中主要向中國購買大量茶葉與瓷器",
        ],
        "answerIndex": 2,
        "hint1": "先看資料甲中「白銀流向」與「鴉片數量變化」的描述，逐一比對選項。",
        "hint2": "英國賣給中國的商品有限，真正用來平衡貿易的是從印度走私到中國的鴉片。",
        "explanation": "答案為 (C)。由資料甲可知，英國工業製品與棉織品在中國銷路有限，因此從印度走私鴉片來華，使白銀由中國流向印度再流回英國，且 1799 年至 1839 年鴉片輸入量由 4,113 箱暴增至 40,200 箱。（課本 P.114）",
    },
    {
        "id": 16,
        "type": "素養",
        "question": "根據資料乙，甲午戰後引發列強在中國租借港灣、劃分勢力範圍的直接導火線為何？",
        "options": [
            "俄國以「干涉還遼有功」為藉口，率先向中國要求租借東北",
            "英國在《南京條約》後要求將香港擴大為租界",
            "日本拒絕歸還臺灣與澎湖，引發各國不滿",
            "美國派兵攻占膠州灣，刺激歐洲列強跟進",
        ],
        "answerIndex": 0,
        "hint1": "找出資料乙中「刺激各國紛紛在中國租借港灣及劃分勢力範圍」的前一句因果關係。",
        "hint2": "三國干涉還遼之後，哪一個國家率先以有功為名向中國索取東北利益？",
        "explanation": "答案為 (A)。資料乙明確指出，俄國以干涉還遼有功為藉口向中國要求租借東北，此舉刺激其他國家紛紛在中國租借港灣及劃分勢力範圍（如德國租借膠州灣、勢力範圍擴及山東）。（課本 P.120）",
    },
    {
        "id": 17,
        "type": "基礎",
        "question": "承資料乙，美國提出使中國免於被列強瓜分的政策名稱為何？",
        "options": ["門羅主義", "門戶開放政策", "脫亞入歐論", "君主立憲制"],
        "answerIndex": 1,
        "hint1": "這項政策在各國勢力範圍已劃定後提出，主張尊重中國主權與領土完整、各國貿易機會均等。",
        "hint2": "名稱與「開放」中國市場給各國公平競爭有關。",
        "explanation": "答案為 (B) 門戶開放政策。後因美國提出尊重中國主權和領土完整的門戶開放政策，使中國免於受到列強的瓜分。（課本 P.120）",
    },
]

GROUP_2_PASSAGE = (
    "【題組二】十九世紀後期，東亞各國面臨西方勢力侵略，紛紛提出救國主張。請閱讀下列四份資料，回答第 18～20 題：\n"
    "● 資料一（西元 1867 年提出）：1. 天下政權當還與朝廷（天皇），政令必須由朝廷發布。2. 設置上下議政局，設置議員討論政務，政務必須公開決定。3. 設置近衛軍鞏固帝都東京、擴張海軍。\n"
    "● 資料二（一八六○年代提出）：1. 設立總理各國事務衙門處理外交事務。2. 興辦軍事工業，建設新式軍隊，創建水師。3. 於北京設立同文館、上海設立廣方言館，並派遣學生到外國留學。\n"
    "● 資料三（西元 1867 年提出）：1. 廢止對清廷的朝貢。2. 去除門閥，樹立全民平等權，登用人才。3. 罷除一切冗官，確立警察制度，政令由大臣商議後施行。\n"
    "● 資料四（西元 1902 年法國政治諷刺漫畫與思想家言論）：漫畫中一名腳穿木屐的亞洲人物站在西方各國列強面前，西方各國則睜大眼睛、斜眼看人、微抬下巴與翹腿坐著。右方搭配該國思想家的言論：「作為當今之策，我國不應猶豫，與其坐等鄰國的開明，共同振興亞洲，不如脫離其行列，而與西洋文明國共進退。對待支那（中國）、朝鮮的方法，也不必因其為鄰國而特別予以同情，只要模仿西洋人對他們的態度方式對付即可⋯⋯」"
)

GROUP_2_QUESTIONS = [
    {
        "id": 18,
        "type": "應用",
        "question": "關於資料一、資料二、資料三所代表的國家與改革運動配對，下列何者正確？",
        "options": [
            "資料一：中國／戊戌變法",
            "資料二：日本／明治維新",
            "資料三：朝鮮／甲申政變",
            "資料三：中國／自強運動",
        ],
        "answerIndex": 2,
        "hint1": "從各地專有名詞找線索：資料一有「天皇、東京」，資料二有「總理各國事務衙門、北京」，資料三有「廢止對清廷的朝貢」。",
        "hint2": "朝鮮長期向清廷朝貢，因此主張「廢止對清廷的朝貢」者屬於朝鮮的改革綱領。",
        "explanation": "答案為 (C)。資料一為日本坂本龍馬《船中八策》（相關改革為明治維新）；資料二為中國自強運動；資料三為朝鮮金玉均《十四條政綱》（相關改革為甲申政變）。（課本 P.122）",
    },
    {
        "id": 19,
        "type": "素養",
        "question": "比較資料一、資料二、資料三的救國主張，這三份文件共同強調的重點包含下列哪一項？",
        "options": [
            "政權歸還天皇並定都東京",
            "設置新式軍隊或制度，並重視外交關係",
            "廢止對清廷的朝貢關係",
            "設立京師大學堂並廢除科舉制度",
        ],
        "answerIndex": 1,
        "hint1": "注意題目問的是三份資料的「共同」救國理念，必須在三段文字中都找得到對應。",
        "hint2": "三者皆提及軍事／警察／水師等新式軍隊或制度，且資料一談外交公議、資料二設總理衙門、資料三談廢止對清廷朝貢，均涉及對外關係。",
        "explanation": "答案為 (B)。三項資料中共同包含的救國理念為「設置新式軍隊或制度」（如近衛軍海軍、新式軍隊水師、禁衛隊警察制度）以及「重視外交關係」。（課本 P.122）",
    },
    {
        "id": 20,
        "type": "素養",
        "question": "根據資料四的漫畫與言論判斷，圖中腳穿木屐的人物代表哪一個國家？且西方各國對該國抱持何種態度？",
        "options": [
            "中國；西方各國熱情歡迎中國加入文明國行列",
            "朝鮮；西方各國對朝鮮的改革深表同情",
            "日本；西方各國對日本並不熱忱歡迎，甚至帶有歧視意味",
            "日本；西方各國完全接納日本成為平等的盟友",
        ],
        "answerIndex": 2,
        "hint1": "從「腳穿木屐」以及言論中提到「對待支那（中國）、朝鮮的方法」先鎖定國家。",
        "hint2": "再觀察漫畫中西方各國「斜眼看人、微抬下巴與翹腿坐著」的肢體語言，判斷其態度是否友善。",
        "explanation": "答案為 (C)。該人物腳穿木屐且主張與西洋文明國共進退、模仿西洋人對待中國與朝鮮，故代表「日本」；而西方各國睜大眼睛、斜眼看人、微抬下巴與翹腿坐著的模樣，顯示西方並不熱忱歡迎日本到來，甚至帶有歧視意味。（課本 P.123）",
    },
]


def set_run_font(run, font_name="微軟正黑體", size_pt=11, bold=False, color=None):
    run.font.name = font_name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)
    run.font.size = Pt(size_pt)
    run.bold = bold
    if color:
        run.font.color.rgb = color


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_passage_box(doc, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, "F5F7FA")
    set_cell_margins(cell, top=120, bottom=120, left=160, right=160)

    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="18" w:space="0" w:color="3B82F6"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        "</w:tcBorders>"
    )
    tcPr.append(borders)

    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        r = p.add_run(line)
        set_run_font(r, size_pt=10.5, bold=(idx == 0), color=RGBColor(30, 41, 59))

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(4)


def setup_page(doc):
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(1.6)
        section.bottom_margin = Cm(1.6)
        section.left_margin = Cm(1.8)
        section.right_margin = Cm(1.8)


def add_title(doc, subtitle):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{QUIZ_TITLE}（{subtitle}）")
    set_run_font(r, size_pt=15, bold=True, color=RGBColor(15, 23, 42))

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(10)
    r2 = p2.add_run("範圍：第 5 課全　｜　總題數：20 題（是非 5 題、選擇 9 題、題組 6 題）　｜　配分：每題 5 分，共 100 分")
    set_run_font(r2, size_pt=10, bold=False, color=RGBColor(71, 85, 105))


def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    set_run_font(r, size_pt=12, bold=True, color=RGBColor(30, 64, 175))


def format_options_lines(options):
    labels = ["(A)", "(B)", "(C)", "(D)"]
    formatted = [f"{labels[i]} {opt}" for i, opt in enumerate(options)]
    if all(len(item) <= 14 for item in formatted):
        return ["　　".join(formatted)]
    elif all(len(item) <= 24 for item in formatted):
        return [f"{formatted[0]}　　{formatted[1]}", f"{formatted[2]}　　{formatted[3]}"]
    else:
        return formatted


def add_teacher_detail(doc, q, ans_text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.2

    r_ans = p.add_run(f"【答案】{ans_text}　｜　【難度】{q['type']}\n")
    set_run_font(r_ans, size_pt=10, bold=True, color=RGBColor(185, 28, 28))

    r_h1 = p.add_run(f"• 提示一（審題關鍵）：{q['hint1']}\n")
    set_run_font(r_h1, size_pt=9.5, color=RGBColor(51, 65, 85))

    r_h2 = p.add_run(f"• 提示二（解題線索）：{q['hint2']}\n")
    set_run_font(r_h2, size_pt=9.5, color=RGBColor(51, 65, 85))

    r_exp = p.add_run(f"• 詳解與出處：{q['explanation']}")
    set_run_font(r_exp, size_pt=9.5, color=RGBColor(15, 23, 42))


def build_quiz(is_teacher: bool, out_path: str):
    doc = Document()
    setup_page(doc)
    add_title(doc, "教師詳解卷" if is_teacher else "學生卷")

    if is_teacher:
        # 解答速查表
        p_sum = doc.add_paragraph()
        p_sum.paragraph_format.space_before = Pt(2)
        p_sum.paragraph_format.space_after = Pt(4)
        r_sum = p_sum.add_run("【解答速查表】")
        set_run_font(r_sum, size_pt=11, bold=True, color=RGBColor(15, 23, 42))

        all_q = TF_QUESTIONS + MC_QUESTIONS + GROUP_1_QUESTIONS + GROUP_2_QUESTIONS
        labels = ["A", "B", "C", "D"]
        tbl = doc.add_table(rows=4, cols=10)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.style = "Table Grid"
        for block_idx, start_idx in enumerate([0, 10]):
            hdr_row = block_idx * 2
            ans_row = hdr_row + 1
            for col in range(10):
                q = all_q[start_idx + col]
                c_hdr = tbl.cell(hdr_row, col)
                set_cell_shading(c_hdr, "E2E8F0")
                p_h = c_hdr.paragraphs[0]
                p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rh = p_h.add_run(str(q["id"]))
                set_run_font(rh, size_pt=9.5, bold=True)

                ans_val = q["answer"] if "answer" in q else labels[q["answerIndex"]]
                c_ans = tbl.cell(ans_row, col)
                p_a = c_ans.paragraphs[0]
                p_a.alignment = WD_ALIGN_PARAGRAPH.CENTER
                ra = p_a.add_run(ans_val)
                set_run_font(ra, size_pt=10, bold=True, color=RGBColor(185, 28, 28))

    # 第一大題：是非題
    add_section_heading(doc, "一、是非題（每題 5 分，共 25 分）")
    for q in TF_QUESTIONS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(4 if not is_teacher else 2)
        p.paragraph_format.line_spacing = 1.25
        blank = f"（ {q['answer']} ）" if is_teacher else "（　）"
        r = p.add_run(f"{blank} {q['id']}. {q['question']}")
        set_run_font(r, size_pt=10.5)
        if is_teacher:
            add_teacher_detail(doc, q, q["answer"])

    # 第二大題：單選題
    add_section_heading(doc, "二、單選題（每題 5 分，共 45 分）")
    labels = ["(A)", "(B)", "(C)", "(D)"]
    for q in MC_QUESTIONS:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.25
        ans_letter = ["A", "B", "C", "D"][q["answerIndex"]]
        blank = f"（ {ans_letter} ）" if is_teacher else "（　）"
        r = p.add_run(f"{blank} {q['id']}. {q['question']}")
        set_run_font(r, size_pt=10.5)

        for opt_line in format_options_lines(q["options"]):
            po = doc.add_paragraph()
            po.paragraph_format.left_indent = Cm(0.7)
            po.paragraph_format.space_before = Pt(0)
            po.paragraph_format.space_after = Pt(2)
            po.paragraph_format.line_spacing = 1.2
            ro = po.add_run(opt_line)
            set_run_font(ro, size_pt=10.5)

        if is_teacher:
            add_teacher_detail(doc, q, labels[q["answerIndex"]])

    # 第三大題：題組題
    add_section_heading(doc, "三、題組題（每題 5 分，共 30 分）")

    for passage, qs in [(GROUP_1_PASSAGE, GROUP_1_QUESTIONS), (GROUP_2_PASSAGE, GROUP_2_QUESTIONS)]:
        add_passage_box(doc, passage)
        for q in qs:
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.25
            ans_letter = ["A", "B", "C", "D"][q["answerIndex"]]
            blank = f"（ {ans_letter} ）" if is_teacher else "（　）"
            r = p.add_run(f"{blank} {q['id']}. {q['question']}")
            set_run_font(r, size_pt=10.5)

            for opt_line in format_options_lines(q["options"]):
                po = doc.add_paragraph()
                po.paragraph_format.left_indent = Cm(0.7)
                po.paragraph_format.space_before = Pt(0)
                po.paragraph_format.space_after = Pt(2)
                po.paragraph_format.line_spacing = 1.2
                ro = po.add_run(opt_line)
                set_run_font(ro, size_pt=10.5)

            if is_teacher:
                add_teacher_detail(doc, q, labels[q["answerIndex"]])

    doc.save(out_path)
    print(f"Saved: {out_path}")


def load_from_json(json_path: str):
    import json
    global QUIZ_TITLE, TF_QUESTIONS, MC_QUESTIONS, GROUP_1_PASSAGE, GROUP_1_QUESTIONS, GROUP_2_PASSAGE, GROUP_2_QUESTIONS
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    QUIZ_TITLE = f"{data['unitTitle']}隨堂測驗卷"
    qs = data["questions"]
    TF_QUESTIONS = []
    MC_QUESTIONS = []
    groups = {}
    for q in qs:
        qtype = q.get("questionType")
        if qtype == "tf" or (not qtype and q.get("options") == ["O（正確）", "X（錯誤）"]):
            item = dict(q)
            item["answer"] = "O" if q["answerIndex"] == 0 else "X"
            TF_QUESTIONS.append(item)
        elif qtype == "group" or q.get("passage"):
            p = q.get("passage", "")
            groups.setdefault(p, []).append(q)
        else:
            MC_QUESTIONS.append(q)
    group_items = list(groups.items())
    GROUP_1_PASSAGE, GROUP_1_QUESTIONS = group_items[0] if len(group_items) > 0 else ("", [])
    GROUP_2_PASSAGE, GROUP_2_QUESTIONS = group_items[1] if len(group_items) > 1 else ("", [])


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="Path to quiz JSON file")
    parser.add_argument("--prefix", default="國中歷史2上_第5課_隨堂測驗卷", help="Output filename prefix")
    args = parser.parse_args()
    if args.json:
        load_from_json(args.json)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    build_quiz(False, os.path.join(OUTPUT_DIR, f"{args.prefix}_學生卷.docx"))
    build_quiz(True, os.path.join(OUTPUT_DIR, f"{args.prefix}_教師詳解卷.docx"))
