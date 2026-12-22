# Master source list

All sources searched while building this dataset (accessed 2026-12-17), including the ones that failed. Each device folder has its own `sources.md`, and each `manuals/` and `images/` folder has a `sources.md` that maps files to URLs.

Trust order: 1 manufacturer service manual / HMM → 2 manufacturer user guide / KB → 3 iFixit → 4 forums, reviews, mirrors.

## Laptops

### Dell Latitude 7400 → `laptops/dell/latitude_7400/`
| URL | Found | Status |
|---|---|---|
| https://www.dell.com/support/manuals/en-us/latitude-14-7400-laptop/lat7400_service_manual/ | Official service manual. Base cover 8 captive screws; battery: pull tag first, then 2 captive screws (1 on 3-cell); Li-ion precautions; flea power 20 s; coin cell; memory; heatsink 6x M2x3; display 1x M2x4 + 6x M2.5x4; system board full steps | read (text extract in `manuals/`) |
| https://dl.dell.com/topicspdf/latitude-14-7400-laptop_owners-manual_en-us.pdf | PDF version | 403 – manual download |
| https://www.dell.com/support/kbdoc/en-us/000142579 | Old teardown KB | 404 retired |
| https://www.ifixit.com/Guide/Dell+Latitude+7400+Battery+Replacement/198636 | 8x 3 mm cover screws, 2 captive battery screws, photos | ok, agrees with Dell |
| https://www.ifixit.com/Guide/Dell+Latitude+7400+Display+Assembly+Replacement/208102 | display photos; "six 3 mm captive" hinge screws | conflicts with Dell (M2.5x4) |
| https://www.ifixit.com/Guide/Dell+Latitude+7400+Motherboard+Replacement/200748 | motherboard; flagged Missing Steps | low trust |
| https://www.ifixit.com/Guide/Dell+Latitude+7400+CMOS+Battery+Replacement/200892 | coin cell | ok |
| https://www.ifixit.com/Guide/Dell+Latitude+7400+Wireless+Card+Replacement/208104 | WLAN | ok |

### Lenovo ThinkPad X390 → `laptops/lenovo/thinkpad_x390/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/tp_t490s_x390_hmm_en.pdf | HMM: UEFI battery disable; base cover 5 captive; battery 4x M2x4.5 (0.181 Nm); system board 4x M2x3 + 2x M2x2.2; LCD 6x M2.5x4.5 (0.294 Nm) | stored |
| https://download.lenovo.com/pccbbs/mobiles_pdf/t490s_x390_ug_v2_en.pdf | User guide | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Battery+Replacement/145613 | 5 captive cover screws, 4x 5.2 mm battery screws | count agrees, length conflicts |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Display+Replacement/148344 | LCD panel photos | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Motherboard+Replacement/148346 | 11 screws | conflicts with HMM |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+Fan+Replacement/145642 | fan | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+X390+SSD+Replacement/148345 | SSD | listed |
| https://pcsupport.lenovo.com/ | product pages | blocked to scripts |

### Lenovo ThinkBook 14s Yoga ITL (20WE/20WF) → `laptops/lenovo/thinkbook_14s_yoga_itl/`
User's "lenovo yoga 14s think book" interpreted as this model.
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/consumer/mobiles_pub/thinkbook_14s_yoga_hmm.pdf | HMM: lower case 6 captive + 4 screws; battery 3x M2xL4.0; LCD 4x M2.5xL5.5; system board | stored |
| https://download.lenovo.com/consumer/mobiles_pub/thinkbook_14s_yoga_ug_en.pdf | User guide | stored |
| https://manualslib.com/manual/2472490/Lenovo-Thinkbook-14s-Yoga.html | Mirror of HMM | ok |
| https://laptopmedia.com/highlights/inside-lenovo-thinkbook-14s-yoga-disassembly-and-upgrade-options/ | Second source: 10 Torx cover screws, photo of the inside measured for screw positions | linked |
| iFixit search | nothing for this model | none |

### Lenovo ThinkPad T480 → `laptops/lenovo/thinkpad_t480/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/t480_hmm_en.pdf | HMM: UEFI battery disable, removable battery, 6 captive cover screws, built-in battery 2x M2x3, board 6x M2x3, LCD 4x M2.5x4 | stored |
| https://download.lenovo.com/pccbbs/mobiles_pdf/t480_ug_en.pdf | User guide | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Back+Cover+Replacement/139940 | 6 captive screws | agrees |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Internal+Battery+Replacement/139942 | 2x 4.6 mm battery screws | length differs |

### Lenovo ThinkPad T470 → `laptops/lenovo/thinkpad_t470/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/t470_hmm_en.pdf | HMM: UEFI battery disable, 6 captive cover screws, built-in battery (table 3 / figure 2 screws), board 6x M2x3, LCD 5x M2.5x4 | stored |
| https://download.lenovo.com/pccbbs/mobiles_pdf/t470_ug_en.pdf | User guide | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Bottom+Cover+Replacement/140359 | 6 captive screws, clip order | agrees |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Internal+Battery+Replacement/141262 | 2x 5 mm battery screws | conflicts with HMM table |

### Lenovo ThinkPad T14 Gen 1 → `laptops/lenovo/thinkpad_t14_gen_1/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen1_p14s_gen1_hmm_en.pdf | HMM: UEFI battery disable, 6 captive cover screws, battery 4x M2x4, board 4+1+3 screws, LCD 4x M2.5x4 | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Battery+Replacement/200043 | 6 captive screws, 4x 4.6 mm battery screws | agrees (length differs) |

### HP EliteBook 840 G5 → `laptops/hp/elitebook_840_g5/`
| URL | Found | Status |
|---|---|---|
| https://kaas.hpcloud.hp.com/pdf-public/pdf_13037776_en-US-1.pdf | Official MSG (840/846 G5 Healthcare Edition): cover 7 captive, battery 5x Torx T8, display 5x M2.5x5, board 7x M2.5x3 | stored |
| https://support.hp.com/ie-en/product/setup-user-guides/hp-elitebook-840-g5-notebook-pc/model/2100227884 | standard MSG listed | guide list did not load |
| https://h10032.www1.hp.com/ctg/Manual/c05922740.pdf | old standard MSG link | 404 |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Back+Cover+Replacement/109893 | 8 screws, Phillips #1 | count differs |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Battery+Replacement/109791 | Torx T9 battery screws | driver differs |

### Searched, not used (HP)
| URL | Result |
|---|---|
| https://h10032.www1.hp.com/ctg/Manual/c06189562.pdf, https://h10032.www1.hp.com/ctg/Manual/c06048523.pdf | 404 |
| https://kaas.hpcloud.hp.com/pdf-public/pdf_12648735_en-US-1.pdf | HP ZBook 15v G5 MSG (other model) |
| https://h10032.www1.hp.com/ctg/Manual/c06146792.pdf | HP 14 Laptop PC MSG (other model) |

## Screens

### HP ZR2440w → `screens/hp/zr2440w/`
| URL | Found | Status |
|---|---|---|
| https://h22235.www2.hp.com/hpinfo/globalcitizenship/environment/productdata/disassemblymonitors.html | HP EOL disassembly index | expired TLS cert, not bypassed |
| https://manuals.plus/m/ae07bcaeffa34bb3c26d39c44a45dffb20f789a16ce26fec6e51d0fbbf4f51bb | ZR2440w EOL PDF mirror (34 pp, W-LED, LM240WU8-SLA1) | 403 – manual download |
| https://www.nodevice.com/service-manuals/monitor/hp/zr2440w | listing | no content |
| https://www.documents.philips.com/doclib/enc/10744542/ZR24_Disassembly.pdf | Sibling ZR24w EOL procedure | stored (RELATED_MODEL) |
| https://www.manualslib.com/manual/1602725 | Sibling ZR2040w EOL procedure | read |
| https://support.hp.com/us-en/product/hp-zr2440w-24-inch-led-backlit-ips-monitor/5163690 | support page | listed |
| https://tftcentral.co.uk/reviews/hp_zr2440w.htm | W-LED backlight confirmed | ok |
| https://images10.newegg.com/Manufacturer-Brochure/Manufacturer_Brochure_24-176-221.pdf | HP brochure: mercury-free LED | ok |
| https://manualmachine.com/lgdisplay/lm240wu8sla1/4717753-specification | LG panel spec | ok |
| https://www.badcaps.net/forum/troubleshooting-hardware-devices-and-electronics-theory/troubleshooting-computer-displays/42826-hp-zr2440w-backlight-cutting-out | LED driver repair thread | blocked |

### Dell U2311H (U2311Hb) → `screens/dell/u2311h/`
User's "U2311HB" = U2311H; regulatory model U2311Hb.
| URL | Found | Status |
|---|---|---|
| https://dl.dell.com/manuals/all-products/esuprt_electronics/esuprt_display/dell-u2311h_user's%20guide_en-us.pdf | 4-CCFL backlight (mercury), stand removal, 4x M4x10 VESA cover screws | read in browser; 403 to scripts |
| https://www.dell.com/support/kbdoc/en-us/000144813 | No teardown for pre-2018 Dell monitors | ok |
| FlatpanelsHD U2311H review | specs, weight 8.2 kg | ok |

## Generic references
| Reference | Used for |
|---|---|
| EU WEEE Directive 2012/19/EU, Annex VII | selective treatment: batteries, PCBs > 10 cm², LCD > 100 cm², mercury lamps |
| https://www.ifixit.com | community photo guides (CC BY-NC-SA 3.0) |

## Phones

### Apple iPhone 12 → `phones/apple/iphone_12/` (hand-made)
| URL | Found | Status |
|---|---|---|
| https://support.apple.com/en-us/100464 | Official Apple iPhone 12 Repair Manual (HTML). Sections used: battery safety 100299, first steps 100300, screws 100467, tools 100468, SIM 100469, display 100470, speaker 100472, battery 100473, internal view 100465 | read, extract in `manuals/` |
| https://www.ifixit.com/Guide/iPhone+12+Battery+Replacement/140588 | Community battery path; agrees on order (battery connector first) | ok |
| https://www.macrumors.com/how-to/download-apple-self-service-repair-manuals/ | Says Apple manuals exist for iPhone 12/13/SE 2022 families | used to find manuals |

### Samsung Galaxy S21, Galaxy A52, Google Pixel 6 (hand-made from iFixit)
| URL | Found |
|---|---|
| https://www.ifixit.com/Guide/Samsung+Galaxy+S21+Battery+Replacement/148741 | S21 back cover, bracket screws, battery connector, IPA removal |
| https://www.ifixit.com/Guide/Samsung+Galaxy+S21+Motherboard+Replacement/148811 | S21 motherboard |
| https://www.ifixit.com/Guide/Samsung+Galaxy+A52+Battery+Replacement/148528 | A52 battery |
| https://www.ifixit.com/Guide/Google+Pixel+6+Battery+Replacement/148798 | Pixel 6 screen-first battery path, Torx T3 cover |
| https://www.ifixit.com/Guide/How+to+Disconnect+the+Battery+in+the+Google+Pixel+6/148797 | Pixel 6 battery disconnect |

### Bulk drafts (all iPhones, all Samsung phones)
| URL | Found |
|---|---|
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/iPhone | 57 iPhone device pages; battery guides converted to DRAFT yaml by `tools/ifixit_import.py` |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Samsung_Android_Phone | Samsung phone tree (Galaxy S, Note, A, J, M, Z, older models); battery guides converted to DRAFT yaml |
| https://www.ifixit.com/api/2.0/guides/<id> | Step text + images for each converted guide (exact URL in each device `sources.md`) |

## Laptops – bulk drafts and extra manuals

### iFixit laptop categories imported by `tools/ifixit_import.py` (DRAFT guides, battery removal only)
| Root category (API) | Folder |
|---|---|
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Lenovo_Laptop | laptops/lenovo |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Dell_Laptop | laptops/dell |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/HP_Laptop | laptops/hp |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Mac_Laptop | laptops/apple |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Asus_Laptop | laptops/asus |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Acer_Laptop | laptops/acer |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Microsoft_Surface | laptops/microsoft |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Toshiba_Laptop | laptops/toshiba |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Samsung_Laptop | laptops/samsung |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/MSI_Laptop | laptops/msi |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Razer_Laptop | laptops/razer |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Sony_Laptop | laptops/sony |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Fujitsu_Laptop | laptops/fujitsu |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Panasonic_Laptop | laptops/panasonic |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Google_Chromebook | laptops/google |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/LG_Laptop | laptops/lg |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Huawei_Laptop | laptops/huawei (no battery guides found) |

Each draft's own `sources.md` names the exact guide URL.

### Lenovo Hardware Maintenance Manuals found
Found by HEAD requests on `https://download.lenovo.com/pccbbs/mobiles_pdf/` (patterns `<model>_hmm_en.pdf`, `tp_<model>_hmm_en.pdf`, `<a>_<b>_hmm_en.pdf`) and a web search:
t490, t495, t450, tp_x280, e14_gen2_e15_gen2, t14_gen3_p14s_gen3, t14_gen2_p14s_gen2, t15_gen1_p15s_gen1, t470s, e490, e590, l480, l580, p53, p50, t440, a285, tp_t590, tp_p52, tp_p72, tp_p73 (`..._hmm_en.pdf`).
Stored: t490, t495, t450, tp_x280, e14_gen2_e15_gen2, t14_gen3_p14s_gen3, p50, a285. The other files in this list are not stored, because those models have no guide here. Download them from the address above when you make one.
Also exists but not stored: t490_p43s_hmm_en.pdf (combined T490 / P43s manual; T490 has its own manual stored).
Found by search, not yet stored: (x200/x201, t420s, l420/l421/l520, e430/e430c/e435, x9_15_gen1, p16_gen3_t16g_gen3, t14s_gen6_t14s_2in1_gen1, l14_g6_l16_g2).

## Update 2026-12-22: complete X390 and Latitude 7400 guides
| URL | Found |
|---|---|
| https://www.dell.com/support/manuals/en-us/latitude-14-7400-laptop/lat7400_service_manual/ | All 24 removal pages with figures read in a browser (earlier 403 limit was gone) |
| https://www.dell.com/support/manuals/en-us/latitude-14-7400-laptop/lat7400_setup_specifications/ | Official size and battery data |
| https://download.lenovo.com/pccbbs/mobiles_pdf/tp_t490s_x390_hmm_en.pdf | All X390 removal sections (1010-1200, 2010-2060) read, vector drawings measured |
| https://www.ifixit.com/api/2.0/guides/ 145613, 145642, 148344, 148346, 198636, 200748, 208102 | High-resolution photos measured for screw positions |
