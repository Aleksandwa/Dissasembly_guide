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
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Motherboard+Replacement/140250 | motherboard | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Trackpad+Replacement/140277 | trackpad: 4 screws 3.1 mm, falls out of the top | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+Fingerprint+Reader+Replacement/140283 | fingerprint reader photo | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+LCD+Assembly+Replacement/140579 | LCD assembly | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T480+LCD+Screen+Replacement/140589 | lid panel screw photo | ok |

### Lenovo ThinkPad T470 → `laptops/lenovo/thinkpad_t470/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/t470_hmm_en.pdf | HMM: UEFI battery disable, 6 captive cover screws, built-in battery (table 3 / figure 2 screws), board 6x M2x3, LCD 5x M2.5x4 | stored |
| https://download.lenovo.com/pccbbs/mobiles_pdf/t470_ug_en.pdf | User guide | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Bottom+Cover+Replacement/140359 | 6 captive screws, clip order | agrees |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Internal+Battery+Replacement/141262 | 2x 5 mm battery screws | conflicts with HMM table |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Motherboard+Replacement/141261 | motherboard | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Power+Button+Board+Replacement/141428 | power-button card photo | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Display+Assembly+Replacement/141430 | display assembly | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+TrackPad+Replacement/141431 | trackpad: 4 screws 4 mm, taken out through the top | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Fingerprint+Reader+Replacement/141288 | fingerprint reader photo | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T470+Coin+Cell+Battery+Replacement/140858 | coin cell | listed |

### Lenovo ThinkPad T14 Gen 1 → `laptops/lenovo/thinkpad_t14_gen_1/`
| URL | Found | Status |
|---|---|---|
| https://download.lenovo.com/pccbbs/mobiles_pdf/t14_gen1_p14s_gen1_hmm_en.pdf | HMM: UEFI battery disable, 6 captive cover screws, battery 4x M2x4, board 4+1+3 screws, LCD 4x M2.5x4 | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Battery+Replacement/200043 | 6 captive screws, 4x 4.6 mm battery screws | agrees (length differs) |
| https://download.lenovo.com/pccbbs/mobiles_pdf/t14_t15_p14s_p15s_ug_en.pdf | User guide for T14, T15, P14s and P15s Gen 1. Outer size 329 x 227 x 17.9 mm (PDF p.17) | stored |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+SSD+Replacement/198858 | SSD: 1 screw 3.3 mm | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Touchpad+Replacement/200223 | trackpad: 4 screws, ribbon | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+RAM+Replacement/200882 | memory module | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Screen+Replacement/201085 | screen | listed |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Fan+and+Heat+Sink+Assembly+Replacement/208109 | fan: plug and 5 screws | ok |
| https://www.ifixit.com/Guide/Replacing+Lenovo+ThinkPad+T14+Gen+1+Ethernet+Port/208141 | Ethernet board | ok |
| https://www.ifixit.com/Guide/Lenovo+ThinkPad+T14+Gen+1+Speaker+Replacement/208147 | speaker bar, best photo of the bare board | ok |

### HP EliteBook 840 G5 → `laptops/hp/elitebook_840_g5/`
| URL | Found | Status |
|---|---|---|
| https://kaas.hpcloud.hp.com/pdf-public/pdf_13037776_en-US-1.pdf | Official MSG (840/846 G5 Healthcare Edition): cover 7 captive, battery 5x Torx T8, display 5x M2.5x5, board 7x M2.5x3 | stored |
| https://support.hp.com/ie-en/product/setup-user-guides/hp-elitebook-840-g5-notebook-pc/model/2100227884 | standard MSG listed | guide list did not load |
| https://h10032.www1.hp.com/ctg/Manual/c05922740.pdf | old standard MSG link | 404 |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Back+Cover+Replacement/109893 | 8 screws, Phillips #1 | count differs |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Battery+Replacement/109791 | Torx T9 battery screws. Photos seem to show the larger 850 G5 | do not use for positions |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Keyboard+Replacement/123530 | keyboard: 2 screws marked KB, clips, ribbons. Its overview photo shows a 50 Wh battery that matches the HP guide and was used for the positions | ok |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+Fan+Replacement/132519 | fan: 4 screws from the top, 2 from below, plug | count differs from HP (5 + 2) |
| https://www.ifixit.com/Guide/HP+EliteBook+840+G5+RAM+Replacement/109792 | memory modules | ok |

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
The drafts were removed on 2026-12-26, see the last section.
| URL | Found |
|---|---|
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/iPhone | 57 iPhone device pages; battery guides converted to DRAFT yaml by `tools/ifixit_import.py` |
| https://www.ifixit.com/api/2.0/wikis/CATEGORY/Samsung_Android_Phone | Samsung phone tree (Galaxy S, Note, A, J, M, Z, older models); battery guides converted to DRAFT yaml |
| https://www.ifixit.com/api/2.0/guides/<id> | Step text + images for each converted guide (exact URL in each device `sources.md`) |

## Laptops – bulk drafts and extra manuals
The drafts were removed on 2026-12-26, see the last section. The manuals were kept.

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

## Update 2026-12-26: one example per device class

| Guide | URL | Found | Status |
|---|---|---|---|
| `phones/apple/iphone_11` | https://www.ifixit.com/Guide/iPhone+11+Battery+Replacement/127450 | iPhone 11 Battery Replacement (49 steps) | read in full |
| `phones/apple/iphone_11` | https://www.ifixit.com/Guide/iPhone+11+Logic+Board+Replacement/127445 | iPhone 11 Logic Board Replacement (45 steps) | read in full |
| `tablets/apple/ipad_6_wi_fi` | https://www.ifixit.com/Guide/iPad+6+Wi-Fi+Battery+Replacement/107043 | iPad 6 Wi-Fi Battery Replacement (108 steps) | read in full |
| `screens/dell/173fpb` | https://www.ifixit.com/Guide/Dell+Monitor+173FPb+Power+Supply+Replacement/158112 | Dell Monitor 173FPb Power Supply Replacement (18 steps) | read in full |
| `desktops/lenovo/thinkcentre_m710q` | https://download.lenovo.com/pccbbs/thinkcentre_pdf/m710q_ug_hmm_en.pdf | Official user guide and hardware maintenance manual, 53 pages. PDF page numbers are used | stored |
| `all_in_ones/apple/imac_21_5_4k_2017` | https://www.ifixit.com/Guide/iMac+Intel+21.5-Inch+Retina+4K+Display+(2017)+Display+Replacement/95606 | iMac Intel 21.5" Retina 4K Display (2017) Display Replacement (29 steps) | read in full |
| `all_in_ones/apple/imac_21_5_4k_2017` | https://www.ifixit.com/Guide/iMac+Intel+21.5-Inch+Retina+4K+Display+(2017)+Power+Supply+Replacement/95634 | iMac Intel 21.5" Retina 4K Display (2017) Power Supply Replacement (37 steps) | read in full |
| `all_in_ones/apple/imac_21_5_4k_2017` | https://www.ifixit.com/Guide/iMac+Intel+21.5-Inch+Retina+4K+Display+(2017)+Logic+Board+Replacement/95631 | iMac Intel 21.5" Retina 4K Display (2017) Logic Board Replacement (71 steps) | read in full |
| `game_consoles/sony/playstation_4` | https://www.ifixit.com/Guide/PlayStation+4+Fan+Replacement/24722 | PlayStation 4 Fan Replacement (38 steps) | read in full |
| `game_consoles/sony/playstation_4` | https://www.ifixit.com/Guide/PlayStation+4+CUH-1200+Entire+Console+Disassembly/52475 | The later CUH-1200 version: 2 back screws, TR9, other screw counts | read, used only to tell the versions apart |
| `handheld_consoles/nintendo/switch` | https://www.ifixit.com/Guide/Nintendo+Switch+Fan+Replacement/113058 | Nintendo Switch Fan Replacement (28 steps) | read in full |
| `handheld_consoles/nintendo/switch` | https://www.ifixit.com/Guide/Nintendo+Switch+Battery+Replacement/112995 | Nintendo Switch Battery Replacement (20 steps) | read in full |
| `game_controllers/sony/dualshock_4` | https://www.ifixit.com/Guide/DualShock+4+(CUH-ZCT1U)+Battery+Replacement/22074 | DualShock 4 (CUH-ZCT1U) Battery Replacement (14 steps) | read in full |
| `game_controllers/sony/dualshock_4` | https://www.ifixit.com/Guide/How+to+Remove+the+Motherboard+in+Your+DualShock+4+(CUH-ZCT1U)/156967 | How to Remove the Motherboard in Your DualShock 4 (CUH-ZCT1U) (20 steps) | read in full |
| `smartwatches/apple/watch_series_3` | https://www.ifixit.com/Guide/Apple+Watch+Series+3+Battery+Replacement/115763 | Apple Watch Series 3 Battery Replacement (11 steps) | read in full |
| `earbuds/samsung/galaxy_buds` | https://www.ifixit.com/Guide/Samsung+Galaxy+Buds+Battery+Replacement/127556 | Samsung Galaxy Buds Battery Replacement (10 steps) | read in full |
| `headphones/sony/wh_1000xm3` | https://www.ifixit.com/Guide/Sony+WH-1000XM3+Battery+Replacement/147364 | Sony WH-1000XM3 Battery Replacement (16 steps) | read in full |
| `headphones/sony/wh_1000xm3` | https://www.ifixit.com/Teardown/SONY+WH-1000XM3+Teardown/128715 | Screw count of the left cup only | read, too thin for a step |
| `speakers/jbl/flip_4` | https://www.ifixit.com/Guide/JBL+Flip+4+Battery+Replacement/114461 | JBL Flip 4 Battery Replacement (5 steps) | read in full |
| `speakers/jbl/flip_4` | https://www.ifixit.com/Guide/JBL+Flip+4+Controls+Board+Replacement/114498 | JBL Flip 4 Controls Board Replacement (4 steps) | read in full |
| `music_players/apple/ipod_classic` | https://www.ifixit.com/Guide/iPod+Classic+Battery+Replacement/561 | iPod Classic Battery Replacement (24 steps) | read in full |
| `music_players/apple/ipod_classic` | https://www.ifixit.com/Guide/iPod+Classic+Hard+Drive+Replacement/564 | iPod Classic Hard Drive Replacement (25 steps) | read in full |
| `music_players/apple/ipod_classic` | https://www.ifixit.com/Guide/iPod+Classic+Click+Wheel+Replacement/571 | iPod Classic Click Wheel Replacement (38 steps) | read in full |
| `media_players/apple/apple_tv_4k` | https://www.ifixit.com/Guide/Apple+TV+4K+Power+Supply+Replacement/115189 | Apple TV 4K Power Supply Replacement (10 steps) | read in full |
| `media_players/apple/apple_tv_4k` | https://www.ifixit.com/Teardown/Apple+TV+4K+Teardown/97511 | Apple TV 4K Teardown (11 steps) | read in full |
| `e_readers/amazon/kindle_paperwhite_3` | https://www.ifixit.com/Guide/Kindle+Paperwhite+3rd+Generation+Battery+Replacement/61550 | Kindle Paperwhite 3rd Generation Battery Replacement (6 steps) | read in full |
| `e_readers/amazon/kindle_paperwhite_3` | https://www.ifixit.com/Guide/Kindle+Paperwhite+3rd+Generation+Motherboard+Replacement/61696 | Kindle Paperwhite 3rd Generation Motherboard Replacement (12 steps) | read in full |
| `cameras/canon/eos_rebel_t3i` | https://www.ifixit.com/Guide/Canon+EOS+Rebel+T3i+Motherboard+Replacement/50560 | Canon EOS Rebel T3i Motherboard Replacement (14 steps) | read in full |
| `cameras/canon/eos_rebel_t3i` | https://www.ifixit.com/Guide/Canon+EOS+Rebel+T3i+Screen+Replacement/50552 | Canon EOS Rebel T3i Screen Replacement (7 steps) | read in full |
| `security_cameras/swann/wifi_indoor` | https://www.ifixit.com/Guide/Swann+Wi-Fi+Indoor+Security+Camera+Case+Replacement/128414 | Swann Wi-Fi Indoor Security Camera Case Replacement (3 steps) | read in full |
| `security_cameras/swann/wifi_indoor` | https://www.ifixit.com/Guide/Swann+Wi-Fi+Indoor+Security+Camera+Infrared+LED+Replacement/127810 | Swann Wi-Fi Indoor Security Camera Infrared LED Replacement (5 steps) | read in full |
| `drones/dji/mavic_pro` | https://www.ifixit.com/Guide/DJI+Mavic+Pro+Upper+Shell+Replacement/114365 | DJI Mavic Pro Upper Shell Replacement (7 steps) | read in full |
| `drones/dji/mavic_pro` | https://www.ifixit.com/Guide/DJI+Mavic+Pro+WiFi+Board+Replacement/114369 | DJI Mavic Pro WiFi Board Replacement (9 steps) | read in full |
| `keyboards/apple/magic_keyboard_2_a2450` | https://www.ifixit.com/Guide/Apple+Magic+Keyboard+2+A2450+Motherboard+Replacement/171626 | Apple Magic Keyboard 2 A2450 Motherboard Replacement (4 steps) | read in full |
| `mice/logitech/mx_master` | https://www.ifixit.com/Guide/Logitech+MX+Master+Battery+Replacement/141816 | Logitech MX Master Battery Replacement (17 steps) | read in full |
| `mice/logitech/mx_master` | https://www.ifixit.com/Guide/Logitech+MX+Master+Mouse+Battery+Replacement/161357 | Logitech MX Master Mouse Battery Replacement (9 steps) | read in full |
| `printers/hp/laserjet_p1102w` | https://www.ifixit.com/Guide/HP+LaserJet+P1102w+Motherboard+Replacement/114661 | HP LaserJet P1102w Motherboard Replacement (9 steps) | read in full |
| `printers/hp/laserjet_p1102w` | https://www.ifixit.com/Guide/HP+LaserJet+P1102w+Power+Plug+Replacement/114657 | HP LaserJet P1102w Power Plug Replacement (10 steps) | read in full |
| `printers/hp/laserjet_p1102w` | https://www.ifixit.com/Guide/HP+LaserJet+P1102w+Drive+Belt+Replacement/115183 | HP LaserJet P1102w Drive Belt Replacement (11 steps) | read in full |
| `projectors/benq/ht1075` | https://www.ifixit.com/Guide/BenQ+HT1075+Projector+Bulb+Replacement/98269 | BenQ HT1075 Projector Bulb Replacement (8 steps) | read in full |
| `projectors/benq/ht1075` | https://www.ifixit.com/Guide/BenQ+HT1075+Projector+Circuit+Board+Replacement/98302 | BenQ HT1075 Projector Circuit Board Replacement (12 steps) | read in full |
| `projectors/benq/ht1075` | https://www.ifixit.com/Guide/BenQ+HT1075+Projector+Fan+Replacement/98301 | BenQ HT1075 Projector Fan Replacement (8 steps) | read in full |
| `tvs/samsung/ln40c530f` | https://www.ifixit.com/Guide/Samsung+LN40C530F+TV++Board(s)+Replacement/112347 | Samsung LN40C530F TV  Board(s) Replacement (7 steps) | read in full |
| `routers/linksys/wrt54g` | https://www.ifixit.com/Guide/Linksys+WRT54G+Motherboard+Replacement/7017 | Linksys WRT54G Motherboard Replacement (7 steps) | read in full |
| `external_drives/western_digital/elements_desktop` | https://www.ifixit.com/Guide/How+to+Shuck+a+WD+Elements+External+Hard+Drive/137646 | How to Shuck a WD Elements External Hard Drive (14 steps) | read in full |
| `power_banks/xiaomi/mi_power_bank_10400` | https://www.ifixit.com/Teardown/Xiaomi+Mi+Power+Bank++10400mAh+Teardown/113545 | Xiaomi Mi Power Bank  10400mAh Teardown (3 steps) | read in full |
| `robot_vacuums/irobot/roomba_650` | https://www.ifixit.com/Guide/iRobot+Roomba+650+Battery+Replacement/36788 | iRobot Roomba 650 Battery Replacement (3 steps) | read in full |
| `robot_vacuums/irobot/roomba_650` | https://www.ifixit.com/Guide/Roomba+650+wheel+module+Disassembly/97733 | Roomba 650 wheel module Disassembly (11 steps) | read in full |
| `robot_vacuums/irobot/roomba_650` | https://www.ifixit.com/Guide/iRobot+Roomba+650+Side+Brush+Motor+Replacement/36792 | iRobot Roomba 650 Side Brush Motor Replacement (5 steps) | read in full |
| `vacuum_cleaners/dyson/v8` | https://www.ifixit.com/Guide/Dyson+V8+Battery+Replacement/224767 | Dyson V8 Battery Replacement (11 steps) | read in full |
| `power_tools/skil/x_drive_2887` | https://www.ifixit.com/Guide/Skil+X-Drive+18V+Cordless+Drill+Model+No.+2887+Trigger+Replacement/31098 | Skil X-Drive 18V Cordless Drill Model No. 2887 Trigger Replacement (14 steps) | read in full |
| `ups/apc/back_ups_450` | https://www.ifixit.com/Guide/APC+Back-UPS+450+battery+Replacement/161234 | APC Back-UPS 450 battery Replacement (4 steps) | read in full |
| `calculators/texas_instruments/ti_84_plus` | https://www.ifixit.com/Guide/TI-84+Plus+Disassembly/117983 | TI-84 Plus Disassembly (7 steps) | read in full |
| `thermostats/nest/learning_thermostat_2nd_gen` | https://www.ifixit.com/Guide/Nest+Learning+Thermostat+2nd+Generation+Base+Motherboard+Replacement/30864 | Nest Learning Thermostat 2nd Generation Base Motherboard Replacement (7 steps) | read in full |
| `thermostats/nest/learning_thermostat_2nd_gen` | https://www.ifixit.com/Guide/Nest+Learning+Thermostat+2nd+Generation+Battery+Replacement/30626 | Nest Learning Thermostat 2nd Generation Battery Replacement (7 steps) | read in full |
| `thermostats/nest/learning_thermostat_2nd_gen` | https://www.ifixit.com/Guide/Nest+Learning+Thermostat+2nd+Generation+Motherboard++Replacement/31037 | Nest Learning Thermostat 2nd Generation Motherboard  Replacement (16 steps) | read in full |
| `vr_headsets/valve/index` | https://www.ifixit.com/Guide/Valve+Index+Headset+Motherboard+Replacement/150320 | Valve Index Headset Motherboard Replacement (21 steps) | read in full |

Searched, nothing usable:

| Searched | Result |
|---|---|
| Lenovo ThinkCentre M720q user guide and HMM on download.lenovo.com (several file names) | 404. The M710q manual was found and used |
| iFixit category pages for ThinkCentre M720q, Netgear R7000, HP DeskJet 3630, Epson WF-2630, Samsung UN40H5003AF, E320i, GoPro Hero7, Logitech G502, K120, Corsair K70, Anker PowerCore 10000, Epson 2030, Xiaomi M365 | 404 on the API under the names tried |
| iFixit 152882 (Watch Series 3 Taptic Engine) | Page exists, 0 steps |
| iFixit 77717 (HP LE2202X), 209257 (Dell E2310H) | First one read, Dell 173FPb was more complete. Second one has no steps |
| Microwave ovens | Not searched on purpose: high-voltage capacitor |

## Update 2026-12-26: second round of device classes

197 search terms were sent to the iFixit search API.

| Guide | URL | Found | Status |
|---|---|---|---|
| `graphics_cards/msi/rtx_3080_suprim` | https://www.ifixit.com/Guide/Nvidia+GeForce+RTX+3080+Thermal+paste+Replacement/255744 | Nvidia GeForce RTX 3080 Thermal paste Replacement (9 steps) | read in full |
| `network_storage/synology/ds218_plus` | https://www.ifixit.com/Guide/SYNOLOGY+DS218++:+a+complete+disassembly+in+rules/112475 | SYNOLOGY DS218 +: a complete disassembly in rules (14 steps) | read in full |
| `docking_stations/lenovo/thinkpad_ultra_dock_40aj` | https://www.ifixit.com/Guide/Lenovo+Thinkpad+Ultra+Dock+AJ40+Disassembly/145498 | Lenovo Thinkpad Ultra Dock AJ40 Disassembly (11 steps) | read in full |
| `scanners/canon/canoscan_n670u` | https://www.ifixit.com/Guide/Canon+CanoScan+N670U+Sensor+Bar+Replacement/51930 | Canon CanoScan N670U Sensor Bar Replacement (15 steps) | read in full |
| `webcams/logitech/c920` | https://www.ifixit.com/Guide/Logitech+C920+Webcam+Disassembly/115077 | Logitech C920 Webcam Disassembly (12 steps) | read in full |
| `network_switches/cisco/catalyst_2960_s` | https://www.ifixit.com/Guide/Cisco+Catalyst+2960-S+Series+Network+Switch+Fan+Replacement/162074 | Cisco Catalyst 2960-S Series Network Switch Fan Replacement (17 steps) | read in full |
| `mobile_hotspots/verizon/jetpack_4g_lte` | https://www.ifixit.com/Guide/Verizon+Jetpack+4G+LTE+Mobile+Hotspot+Screen+Replacement/115059 | Verizon Jetpack 4G LTE Mobile Hotspot Screen Replacement (8 steps) | read in full |
| `smart_home_hubs/philips/hue_bridge_pro` | https://www.ifixit.com/Teardown/Philips+Hue+Bridge+Pro/199547 | Philips Hue Bridge Pro (5 steps) | read in full |
| `smart_speakers/google/home_mini` | https://www.ifixit.com/Guide/Google+Home+Mini+Disassembly/109922 | Google Home Mini Disassembly (5 steps) | read in full |
| `smart_speakers/google/home_mini` | https://www.ifixit.com/Guide/Google+Home+Mini+Speaker+Replacement/109942 | Google Home Mini Speaker Replacement (7 steps) | read in full |
| `smart_speakers/google/home_mini` | https://www.ifixit.com/Guide/Google+Home+Mini+USB+Power+Port+Replacement/110343 | Google Home Mini USB Power Port Replacement (8 steps) | read in full |
| `smart_displays/amazon/echo_show_5` | https://www.ifixit.com/Guide/Amazon+Echo+Show+5+Display+Replacement/155900 | Amazon Echo Show 5 Display Replacement (14 steps) | read in full |
| `soundbars/polk/magnifi` | https://www.ifixit.com/Guide/Polk+MagniFi+Soundbar+Internal+Power+Adapter+Replacement/116735 | Polk MagniFi Soundbar Internal Power Adapter Replacement (3 steps) | read in full |
| `soundbars/polk/magnifi` | https://www.ifixit.com/Guide/Polk+MagniFi+Soundbar+Motherboard+Replacement/116555 | Polk MagniFi Soundbar Motherboard Replacement (4 steps) | read in full |
| `boomboxes/sony/cfd_s05` | https://www.ifixit.com/Guide/Sony+Radio+CD+player+and+cassette+player+CFD-S05+Circuit+Board+Replacement/19918 | Sony Radio CD player and cassette player CFD-S05 Circuit Board Replacement (10 steps) | read in full |
| `portable_radios/majority/eddington` | https://www.ifixit.com/Guide/Majority+Eddington+portable+DAB+radio+Battery+Replacement/219446 | Majority Eddington portable DAB radio Battery Replacement (5 steps) | read in full |
| `clock_radios/impuls/led_alarm_clock` | https://www.ifixit.com/Guide/Impuls+LED+Alarm+Clock+Radio+Disassembly/104213 | Impuls LED Alarm Clock Radio Disassembly (22 steps) | read in full |
| `turntables/technics/sl_1900` | https://www.ifixit.com/Guide/Technics+SL-1900+Turntable+Disassembly/147873 | Technics SL-1900 Turntable Disassembly (7 steps) | read in full |
| `set_top_boxes/tivo/bolt` | https://www.ifixit.com/Guide/TiVo+Bolt+Hard+Drive+Replacement/113140 | TiVo Bolt Hard Drive Replacement (8 steps) | read in full |
| `photo_frames/smartparts/sp800ws` | https://www.ifixit.com/Teardown/SmartParts+SP800WS+Digital+Photo+Frame+Teardown/2294 | SmartParts SP800WS Digital Photo Frame Teardown (12 steps) | read in full |
| `music_keyboards/yamaha/pss_130` | https://www.ifixit.com/Guide/How+to+Replace+a+Speaker+on+a+Yamaha+PSS-130+Keyboard/132815 | How to Replace a Speaker on a Yamaha PSS-130 Keyboard (9 steps) | read in full |
| `camcorders/jazz/hdv178` | https://www.ifixit.com/Guide/Jazz+HDV178+Camcorder+Motherboard+Replacement/5004 | Jazz HDV178 Camcorder Motherboard Replacement (15 steps) | read in full |
| `racing_wheels/logitech/g29` | https://www.ifixit.com/Guide/Logitech+G29+Steering+Wheel+Motherboard+Replacement/155670 | Logitech G29 Steering Wheel Motherboard Replacement (7 steps) | read in full |
| `smart_locks/august/smart_lock_asl_02` | https://www.ifixit.com/Guide/August+Smart+Lock+Accelerometer+Replacement/99384 | August Smart Lock Accelerometer Replacement (5 steps) | read in full |
| `smart_locks/august/smart_lock_asl_02` | https://www.ifixit.com/Guide/August+Smart+Lock+Gear+Replacement/98942 | August Smart Lock Gear Replacement (2 steps) | read in full |
| `video_doorbells/ring/video_doorbell` | https://www.ifixit.com/Guide/Ring+Video+Doorbell++Camera+Replacement/105632 | Ring Video Doorbell  Camera Replacement (5 steps) | read in full |
| `video_doorbells/ring/video_doorbell` | https://www.ifixit.com/Guide/Ring+Video+Doorbell+Battery+Replacement/105644 | Ring Video Doorbell Battery Replacement (2 steps) | read in full |
| `baby_monitors/vtech/vm3254` | https://www.ifixit.com/Guide/VTech+VM3254+Monitor+Circuit+Board+and+Screen+Replacement/159916 | VTech VM3254 Monitor Circuit Board and Screen Replacement (8 steps) | read in full |
| `air_purifiers/fulminare/h13` | https://www.ifixit.com/Guide/Fulminare+H13+True+HEPA+Air+Purifier+Ionizer+Wires+Replacement/162225 | Fulminare H13 True HEPA Air Purifier Ionizer Wires Replacement (6 steps) | read in full |
| `fans/holmes/box_fan` | https://www.ifixit.com/Guide/Holmes+box+fan+motor+replacement/50451 | Holmes box fan motor replacement (8 steps) | read in full |
| `fans/holmes/box_fan` | https://www.ifixit.com/Guide/Holmes+Box+Fan+Cleaning/143516 | Holmes Box Fan Cleaning (9 steps) | read in full |
| `cordless_phones/ge/27990g3` | https://www.ifixit.com/Teardown/GE+27990G3+Cordless+Phone+Teardown/45470 | GE 27990G3 Cordless Phone Teardown (42 steps) | read in full |
| `thermometers/xiaomi/mijia_bluetooth_2` | https://www.ifixit.com/Guide/MiJia+Bluetooth+Thermometer+(2+Battery)+Replacement/176722 | MiJia Bluetooth Thermometer (2 Battery) Replacement (2 steps) | read in full |
| `coffee_makers/mainstays/12_cup_28035441` | https://www.ifixit.com/Guide/Mainstays+White+12+Cup+Drip+Coffee+Maker+28035441+Disassembly/165513 | Mainstays White 12 Cup Drip Coffee Maker 28035441 Disassembly (7 steps) | read in full |
| `electric_kettles/ovente/ks88` | https://www.ifixit.com/Guide/Ovente+Electric+Kettle+KS88+Series+Disassembly/137016 | Ovente Electric Kettle KS88 Series Disassembly (21 steps) | read in full |
| `toasters/bella/kitchensmith_12082` | https://www.ifixit.com/Guide/Bella+KitchenSmith+2+Slice+Toaster+12082+Disassembly/144971 | Bella KitchenSmith 2 Slice Toaster 12082 Disassembly (23 steps) | read in full |
| `rice_cookers/oster/4722` | https://www.ifixit.com/Guide/Oster+Electric+Rice+Cooker+4722-000+Disassembly/177108 | Oster Electric Rice Cooker 4722-000 Disassembly (9 steps) | read in full |
| `blenders/oster/16_speed` | https://www.ifixit.com/Guide/Oster+16-Speed+Blender+Fan+and+Motor+Replacement/25417 | Oster 16-Speed Blender Fan and Motor Replacement (9 steps) | read in full |
| `food_processors/cuisinart/fp_14dca` | https://www.ifixit.com/Guide/Disassembling+Cuisinart+FP-14DCA+Food+Processor/216668 | Disassembling Cuisinart FP-14DCA Food Processor (5 steps) | read in full |
| `kitchen_scales/amazonbasics/ek3211` | https://www.ifixit.com/Guide/EK3211+Kitchen+Scale+Disassembly/137064 | EK3211 Kitchen Scale Disassembly (9 steps) | read in full |
| `electric_toothbrushes/oral_b/pro_1000` | https://www.ifixit.com/Guide/Oral-B+White+Pro+1000+Battery+Replacement/101091 | Oral-B White Pro 1000 Battery Replacement (8 steps) | read in full |
| `electric_shavers/braun/series_4000` | https://www.ifixit.com/Guide/Braun+Shaver+4000+Series+Disassembly/165566 | Braun Shaver 4000 Series Disassembly (4 steps) | read in full |
| `electric_shavers/braun/series_4000` | https://www.ifixit.com/Guide/Braun+Series+4000+Shaver+Replacement+battery+Replacement/165569 | Braun Series 4000 Shaver Replacement battery Replacement (6 steps) | read in full |
| `hair_dryers/braun/satin_hair_3` | https://www.ifixit.com/Guide/Braun+Satin+Hair+3+Hairdryer+Disassembly/104458 | Braun Satin Hair 3 Hairdryer Disassembly (12 steps) | read in full |
| `massage_guns/hyggly/percussive` | https://www.ifixit.com/Guide/Hyggly+Percussive+Massage+Gun+Battery+Replacement/165807 | Hyggly Percussive Massage Gun Battery Replacement (9 steps) | read in full |
| `blood_pressure_monitors/sanitas/sbm67` | https://www.ifixit.com/Guide/Repairing+the+Sanitas+SBM67+blood+pressure+monitor+control+unit+button/199501 | Repairing the Sanitas SBM67 blood pressure monitor control unit button (3 steps) | read in full |
| `fitness_trackers/fitbit/charge_2` | https://www.ifixit.com/Guide/Fitbit+Charge+2+Battery+Replacement/142159 | Fitbit Charge 2 Battery Replacement (22 steps) | read in full |
| `electric_scooters/segway/ninebot_max` | https://www.ifixit.com/Guide/Segway+Ninebot+Max+Battery+Replacement/142867 | Segway Ninebot Max Battery Replacement (6 steps) | read in full |
| `electric_skateboards/razor/razorx_dlx` | https://www.ifixit.com/Guide/RazorX+DLX+Electric+Skateboard+Battery+Replacement/179421 | RazorX DLX Electric Skateboard Battery Replacement (2 steps) | read in full |
| `electric_skateboards/razor/razorx_dlx` | https://www.ifixit.com/Guide/RazorX+DLX+Electric+Skateboard+Control+Module+Replacement/179416 | RazorX DLX Electric Skateboard Control Module Replacement (9 steps) | read in full |
| `gps_navigators/garmin/nuvi_255w` | https://www.ifixit.com/Guide/Garmin+Nuvi+255W+Battery+Replacement/7673 | Garmin Nuvi 255W Battery Replacement (7 steps) | read in full |
| `dash_cams/garmin/dash_cam_20` | https://www.ifixit.com/Guide/Garmin+Dash+Cam+20+Battery+Replacement/73786 | Garmin Dash Cam 20 Battery Replacement (8 steps) | read in full |
| `dash_cams/garmin/dash_cam_20` | https://www.ifixit.com/Guide/Garmin+Dash+Cam+20+Motherboard+Replacement/74805 | Garmin Dash Cam 20 Motherboard Replacement (13 steps) | read in full |
| `car_key_fobs/volkswagen/3g0_959_752` | https://www.ifixit.com/Guide/Volkswagen+Key+Fob+3G0.959.752+Disassembly/146276 | Volkswagen Key Fob 3G0.959.752 Disassembly (1 steps) | read in full |
| `item_trackers/apple/airtag` | https://www.ifixit.com/Guide/AirTag+Battery+Replacement/142990 | AirTag Battery Replacement (4 steps) | read in full |
| `item_trackers/apple/airtag` | https://www.ifixit.com/Teardown/Apple+Air+Tag+Teardown/218935 | Apple Air Tag Teardown (6 steps) | read in full |
| `solar_lanterns/d_light/s2` | https://www.ifixit.com/Guide/d.light+Solar+Lantern+S2+Battery+Replacement/99606 | d.light Solar Lantern S2 Battery Replacement (3 steps) | read in full |
| `solar_lanterns/d_light/s2` | https://www.ifixit.com/Guide/d.light+Solar+Lantern+S2+Circuit+Board+Replacement/100622 | d.light Solar Lantern S2 Circuit Board Replacement (5 steps) | read in full |
| `flashlights/anker/lc_90` | https://www.ifixit.com/Teardown/Anker+LC-90+Rechargeable+Flashlight+Teardown/128244 | Anker LC-90 Rechargeable Flashlight Teardown (4 steps) | read in full |
| `walkie_talkies/kidzlane/walkie_talkie` | https://www.ifixit.com/Guide/Kidzlane+Walkie-Talkie++Battery+Replacement/60942 | Kidzlane Walkie-Talkie  Battery Replacement (2 steps) | read in full |
| `walkie_talkies/kidzlane/walkie_talkie` | https://www.ifixit.com/Guide/Kidzlane+Walkie-Talkie+Antenna+Replacement/60944 | Kidzlane Walkie-Talkie Antenna Replacement (4 steps) | read in full |
| `soldering_irons/ifixit/fixhub` | https://www.ifixit.com/Guide/Smart+Soldering+Iron+Complete+Disassembly/176866 | Smart Soldering Iron Complete Disassembly (16 steps) | read in full |
| `multimeters/ifixit/digital_multimeter` | https://www.ifixit.com/Guide/iFixit+Digital+Multimeter+Batteries+Replacement/163242 | iFixit Digital Multimeter Batteries Replacement (5 steps) | read in full |
| `rc_cars/geardup/ford_mustang_gt` | https://www.ifixit.com/Guide/Geardup+RC+Ford+Mustang+GT+Car+Circuit+Board+Replacement/37068 | Geardup RC Ford Mustang GT Car Circuit Board Replacement (10 steps) | read in full |
| `electronic_toys/hasbro/furby_2012` | https://www.ifixit.com/Guide/Hasbro+furby+2012+Speaker+Replacement/72349 | Hasbro furby 2012 Speaker Replacement (15 steps) | read in full |
| `electronic_toys/hasbro/furby_2012` | https://www.ifixit.com/Guide/Hasbro+furby+2012+DC+Motor+Replacement/72357 | Hasbro furby 2012 DC Motor Replacement (16 steps) | read in full |

Searched, not used:

| Searched | Reason |
|---|---|
| Apple Pencil teardown (52955), LED bulb (158078) | Sealed devices. The pencil guide was seen in the results only, not read |
| Remote control (133997), clothes iron (112061), jump starter (6178) | No model, no screw counts or no opening steps |
| Action camera GoPro Hero 3 (42106), Magic Trackpad (12884), Toshiba DVD player (182488), Wacom DTC 133 (188459) | Only battery cover, or one or two steps |
| Smoke detectors, dehumidifiers, induction cooktops, tube guitar amplifiers | Left out for safety, see README section 6 |
| Hoverboards, e-bikes, car stereos, hearing aids, paper shredders, sewing machines, 3D printers, label printers, garage door openers | Results were empty or, by their titles, about adjustment, cleaning or one single part. Not read in full |

## Update 2026-12-26: unfinished guides removed

1,759 automatic `DRAFT` guides (1,617 laptops, 142 phones) were removed. Each was converted from one iFixit guide, had one or two steps, covered the battery only, and had screw counts guessed from keywords.
They are still in the git history, in commit `fc58a2694d`. Restore one folder with `git checkout fc58a2694d -- laptops/BRAND/MODEL`.

Guide removed, official service manual kept, ready for a real guide:
- `laptops/lenovo/thinkpad_a285`
- `laptops/lenovo/thinkpad_e14_gen_2`
- `laptops/lenovo/thinkpad_p50`
- `laptops/lenovo/thinkpad_t14_gen_3`
- `laptops/lenovo/thinkpad_t450`
- `laptops/lenovo/thinkpad_t490`
- `laptops/lenovo/thinkpad_t495`
- `laptops/lenovo/thinkpad_x280`

## Update 2026-12-26: partial guides completed

48 guides stopped early. 24 now cover all main parts, 24 are still `partial`. The iFixit guides that were added are listed in the `sources.md` of each device. Other new sources:

| Device | URL | What it gave |
|---|---|---|
| `phones/google/pixel_6` | https://storage.googleapis.com/support-kms-prod/iBH0RBq9GRNNP5BOkHF3WCiGXwDl7lUOybEs | Official Google Pixel 6 Repair Manual v2. Linked, not stored |
| `phones/samsung/galaxy_a52` | https://vrm24.com/instructions/how-to-disassemble-samsung-galaxy-a52-sm-a525 | Lower board and motherboard |
| `cameras/canon/eos_rebel_t3i` | https://kolarivision.com/diy-infrared-conversion/canon-eos-rebel-t3i-top-casing-replacement/ | Order, image sensor |
| `calculators/texas_instruments/ti_84_plus` | https://elektrotricks.blogspot.com/2018/05/texas-instruments-ti-84-plus-silver.html | Sister model, used as `provisional` |
| `projectors/benq/ht1075` | https://www.manualslib.com/manual/4597903/Benq-W1070Plus.html | BenQ W1070+ Service Manual: power board, ballast, optical engine |
| `turntables/technics/sl_1900` | https://www.manualslib.com/manual/689429/Technics-Sl-1900-M.html | Service manual: motor, board, transformer |
| `boomboxes/sony/cfd_s05` | https://www.manualslib.com/manual/1193349/Sony-Cfd-S05.html | Service manual: cabinets, main board, power board |
| `boomboxes/sony/cfd_s05` | https://www.manualslib.com/manual/2108516/Sony-Cfd-S07cp.html | Sister model: CD unit, cassette drive |
| `headphones/sony/wh_1000xm3` | https://www.manualslib.com/manual/2070987/Sony-Wh-1000xm3.html | Service manual: boards are soldered |
| `item_trackers/apple/airtag` | https://adamcatley.com/AirTag.html | Board is soldered to its tray |
| `electric_scooters/segway/ninebot_max` | https://joeybabcock.me/blog/electric-scooters/how-to-stlink-fix-bricked-ninebot-max-g30-controller-esc/ | Controller |
| `speakers/jbl/flip_4` | https://hackaday.io/project/162337-reverse-engineering-jbl-flip-4/details | Main board is soldered to the speakers |

Found, but refused automated reading. A person can open them in a browser and save the file in the `manuals` folder of the device:

| Device | Where |
|---|---|
| `printers/hp/laserjet_p1102w` | HP LaserJet Professional P1100 Series Service Manual, on https://www.ifixit.com/Device/HP_LaserJet_P1102w |
| `speakers/jbl/flip_4` | JBL Flip 4 Service Manual, on https://www.ifixit.com/Device/JBL_Flip_4 |
| `vacuum_cleaners/dyson/v8` | Motor guide, https://www.espares.co.uk/advice/careandmaintenance/how-to-replace-the-motor-on-a-dyson-v8-handheld-stick-vacuum |

Searched again without a usable source (all replaced, see the next section): Dell U2311H, HP ZR2440w (recycling sheet refuses reading), TiVo Bolt, Roomba 650, Dyson V8, Echo Show 5 (two teardowns of the 2nd generation leave the glued screen in), Apple Watch Series 3, Xiaomi LYWSD03MMC, Cisco 2960-S, APC BE450G, Yamaha PSS-130, Cuisinart FP-14, Hyggly massage gun, Braun Series 4, Anker LC90, CanoScan N670U.

## Update 2026-12-26: no partial guides left

The 24 guides that still stopped early were finished or replaced by another device of the same class with a complete source. `electric_scooters/segway/ninebot_max` was finished with two more pages. The other 23:

| Removed partial guide | Why | Full guide instead |
|---|---|---|
| `blood_pressure_monitors/sanitas/sbm67` | only the button was covered | `blood_pressure_monitors/welch_allyn/spot_vital_signs_lxi` |
| `camcorders/jazz/hdv178` | screen and lens missing | `camcorders/canon/vixia_hf_r62` |
| `coffee_makers/mainstays/12_cup_28035441` | heater and switch missing | `coffee_makers/hamilton_beach/49980a` |
| `electric_shavers/braun/series_4000` | motor missing | `electric_shavers/panasonic/es2207p` |
| `flashlights/anker/lc_90` | glued head | `flashlights/panasonic/super_lite` |
| `food_processors/cuisinart/fp_14dca` | motor missing | `food_processors/hamilton_beach/70740` |
| `massage_guns/hyggly/percussive` | motor missing | `massage_guns/hy_impact/03110` |
| `multimeters/ifixit/digital_multimeter` | board and screen missing | `multimeters/cen_tech/seven_function` |
| `music_keyboards/yamaha/pss_130` | keys and board missing | `music_keyboards/yamaha/ypg_225` |
| `network_switches/cisco/catalyst_2960_s` | only the fan was covered | `network_switches/netgear/gs105` |
| `portable_radios/majority/eddington` | boards missing | `portable_radios/eton/frx3` |
| `power_tools/skil/x_drive_2887` | motor missing | `power_tools/ryobi/p202` |
| `printers/hp/laserjet_p1102w` | laser, fuser and motor missing | `printers/hp/laserjet_1320` |
| `robot_vacuums/irobot/roomba_650` | main board and brush unit missing | `robot_vacuums/irobot/roomba_980` |
| `scanners/canon/canoscan_n670u` | main board and motor missing | `scanners/visioneer/onetouch_7400_usb` |
| `screens/dell/u2311h` (sources kept) | no teardown exists, Dell says so | `screens/acer/x191` |
| `screens/hp/zr2440w` (sources kept) | official sheet refuses automated reading | `screens/hp/zr24w` |
| `set_top_boxes/tivo/bolt` | main board missing | `set_top_boxes/tivo/premiere_xl4` |
| `smart_displays/amazon/echo_show_5` | glued screen, board missing | `smart_displays/amazon/echo_show_8_3rd_gen` |
| `smartwatches/apple/watch_series_3` | board and sensors missing | `smartwatches/samsung/galaxy_watch_46mm` |
| `thermometers/xiaomi/mijia_bluetooth_2` | only the battery was covered | `thermometers/timex/tx5020` |
| `ups/apc/back_ups_450` | only the battery was covered | `ups/apc/back_ups_pro_1000_s` |
| `vacuum_cleaners/dyson/v8` | motor and board missing | `vacuum_cleaners/dyson/dc56` |

The removed guides are in the git history, in commit `f4dc9018`. Restore one with `git checkout f4dc9018 -- CLASS/BRAND/MODEL`.

Sources of the new guides:

| Device | URL | What | Status |
|---|---|---|---|
| `blood_pressure_monitors/welch_allyn/spot_vital_signs_lxi` | https://patientmonitors.prescottsmed.com/wp-content/uploads/2021/06/Welch-Allyn_SpotCheck-LXi_DisassemblyGuide.pdf | Welch Allyn Service Manual, Spot Vital Signs LXi, chapter 11 (15 pages). Page numbers are the printed ones, 127 to 141 | read in full, stored in `manuals/` |
| `camcorders/canon/vixia_hf_r62` | https://www.ifixit.com/Guide/Canon+Vixia+HF+R62+Motherboard+Replacement/126931 | Canon Vixia HF R62 Motherboard Replacement (26 steps) | read in full |
| `camcorders/canon/vixia_hf_r62` | https://www.ifixit.com/Guide/Canon+Vixia+HF+R62+Display+Panel+Replacement/114710 | Canon Vixia HF R62 Display Panel Replacement (30 steps) | read in full |
| `coffee_makers/hamilton_beach/49980a` | https://www.ifixit.com/Guide/Hamilton+Beach+49980A+Motherboard+Replacement/62502 | Hamilton Beach 49980A Motherboard Replacement (3 steps) | read in full |
| `coffee_makers/hamilton_beach/49980a` | https://www.ifixit.com/Guide/Hamilton+Beach+49980A+Large+Heating+Component+Replacement/62150 | Hamilton Beach 49980A Large Heating Component Replacement (11 steps) | read in full |
| `coffee_makers/hamilton_beach/49980a` | https://www.ifixit.com/Guide/Hamilton+Beach+49980A+Main+Housing+Replacement/62503 | Hamilton Beach 49980A Main Housing Replacement (5 steps) | read in full |
| `coffee_makers/hamilton_beach/49980a` | https://www.ifixit.com/Guide/Hamilton+Beach+49980A+Small+Heating+Component+Replacement/62499 | Hamilton Beach 49980A Small Heating Component Replacement (13 steps) | read in full |
| `coffee_makers/hamilton_beach/49980a` | https://www.ifixit.com/Guide/Hamilton+Beach+49980A+Water+Tubes+Replacement/62514 | Hamilton Beach 49980A Water Tubes Replacement (7 steps) | read in full |
| `electric_shavers/panasonic/es2207p` | https://www.ifixit.com/Guide/Panasonic+ES2207P+Motor+Replacement/100547 | Panasonic ES2207P Motor Replacement (11 steps) | read in full |
| `flashlights/panasonic/super_lite` | https://www.ifixit.com/Teardown/Panasonic+Super+Lite+Flashlight+Teardown/19499 | Panasonic Super Lite Flashlight Teardown (7 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+70740+Bowl+and+Lid+Replacement/78516 | Hamilton Beach 70740 Bowl and Lid Replacement (1 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+Food+Processor+70740+Motor-Cord+Replacement/52347 | Hamilton Beach Food Processor 70740 Motor/Cord Replacement (9 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+70740+Motor+Replacement/79888 | Hamilton Beach 70740 Motor Replacement (8 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+70740+Gears+Replacement/78524 | Hamilton Beach 70740 Gears Replacement (4 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+70740+Power+Knob+Replacement/80067 | Hamilton Beach 70740 Power Knob Replacement (1 steps) | read in full |
| `food_processors/hamilton_beach/70740` | https://www.ifixit.com/Guide/Hamilton+Beach+70740+Internal+switch+Replacement/80078 | Hamilton Beach 70740 Internal switch Replacement (6 steps) | read in full |
| `massage_guns/hy_impact/03110` | https://www.ifixit.com/Guide/Massage+Gun+Battery+Replacement/197576 | Massage Gun Battery Replacement (8 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Fuse+Replacement/103640 | Cen-Tech Seven Function Digital Multimeter Fuse Replacement (6 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Circuit+Board+Replacement/32041 | Cen-Tech Seven Function Digital Multimeter Circuit Board Replacement (5 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Battery+Replacement/32048 | Cen-Tech Seven Function Digital Multimeter Battery Replacement (7 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Screen+Replacement/32066 | Cen-Tech Seven Function Digital Multimeter Screen Replacement (7 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Dial+Replacement/32068 | Cen-Tech Seven Function Digital Multimeter Dial Replacement (7 steps) | read in full |
| `multimeters/cen_tech/seven_function` | https://www.ifixit.com/Guide/Cen-Tech+Seven+Function+Digital+Multimeter+Ball+Bearings+Replacement/32071 | Cen-Tech Seven Function Digital Multimeter Ball Bearings Replacement (8 steps) | read in full |
| `music_keyboards/yamaha/ypg_225` | https://www.ifixit.com/Guide/Yamaha+YPG-225+Main+Circuit+Board+Replacement/11002 | Yamaha YPG-225 Main Circuit Board Replacement (13 steps) | read in full |
| `music_keyboards/yamaha/ypg_225` | https://www.ifixit.com/Guide/Yamaha+YPG-225+Display+Replacement/11102 | Yamaha YPG-225 Display Replacement (14 steps) | read in full |
| `music_keyboards/yamaha/ypg_225` | https://www.ifixit.com/Guide/Yamaha+YPG-225+Speaker+Replacement/10994 | Yamaha YPG-225 Speaker Replacement (11 steps) | read in full |
| `music_keyboards/yamaha/ypg_225` | https://www.ifixit.com/Guide/Yamaha+YPG-225+Keys+Replacement/10918 | Yamaha YPG-225 Keys Replacement (12 steps) | read in full |
| `network_switches/netgear/gs105` | https://www.ifixit.com/Guide/Netgear+ProSAFE+GS105+Gigabit+Switch+Disassembly/113672 | Netgear ProSAFE GS105 Gigabit Switch Disassembly (5 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Rechargeable+Battery+Pack+Replacement/58104 | Eton FRX3 Rechargeable Battery Pack Replacement (2 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Motherboard+Assembly+Replacement/60099 | Eton FRX3 Motherboard Assembly Replacement (13 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Motherboard+Replacement/60105 | Eton FRX3 Motherboard Replacement (14 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Solar+Panel+Replacement/57620 | Eton FRX3 Solar Panel Replacement (9 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+LED+Flashlight+Replacement/60481 | Eton FRX3 LED Flashlight Replacement (9 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+I-O+Board+Replacement/60104 | Eton FRX3 I/O Board Replacement (11 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+FM+Radio+Antenna+Replacement/60103 | Eton FRX3 FM Radio Antenna Replacement (9 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Volume+Dial+Replacement/59656 | Eton FRX3 Volume Dial Replacement (10 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Radio+Mode+Switch+Replacement/60483 | Eton FRX3 Radio Mode Switch Replacement (15 steps) | read in full |
| `portable_radios/eton/frx3` | https://www.ifixit.com/Guide/Eton+FRX3+Dynamo+Unit+Replacement/60097 | Eton FRX3 Dynamo Unit Replacement (16 steps) | read in full |
| `power_tools/ryobi/p202` | https://www.ifixit.com/Guide/Ryobi+P202+Motor+Replacement/40618 | Ryobi P202 Motor Replacement (16 steps) | read in full |
| `power_tools/ryobi/p202` | https://www.ifixit.com/Guide/Ryobi+P202+Trigger+Assembly+Replacement/41096 | Ryobi P202 Trigger Assembly Replacement (6 steps) | read in full |
| `printers/hp/laserjet_1320` | https://www.ifixit.com/Teardown/HP+LaserJet+1320+Teardown/45671 | HP LaserJet 1320 Teardown (58 steps) | read in full |
| `printers/hp/laserjet_1320` | https://www.ifixit.com/Guide/HP+LaserJet+1160+or+1320+Main+Board+Replacement/53179 | HP LaserJet 1160 or 1320 Main Board Replacement (28 steps) | read in full |
| `printers/hp/laserjet_1320` | https://www.ifixit.com/Guide/HP+LaserJet+1160+or+1320+Laser+Assembly+Replacement/53168 | HP LaserJet 1160 or 1320 Laser Assembly Replacement (6 steps) | read in full |
| `printers/hp/laserjet_1320` | https://www.ifixit.com/Guide/HP+LaserJet+1160+or+1320+Main+Motor+Replacement/53181 | HP LaserJet 1160 or 1320 Main Motor Replacement (29 steps) | read in full |
| `robot_vacuums/irobot/roomba_980` | https://www.ifixit.com/Guide/iRobot+Roomba+980+Motherboard+Replacement/100170 | iRobot Roomba 980 Motherboard Replacement (17 steps) | read in full |
| `robot_vacuums/irobot/roomba_980` | https://www.ifixit.com/Guide/iRobot+Roomba+980+Brush+Module+Replacement/99924 | iRobot Roomba 980 Brush Module Replacement (8 steps) | read in full |
| `robot_vacuums/irobot/roomba_980` | https://www.ifixit.com/Guide/iRobot+Roomba+980+Rear+Wheels/99923 | iRobot Roomba 980 Rear Wheels (6 steps) | read in full |
| `robot_vacuums/irobot/roomba_980` | https://www.ifixit.com/Guide/iRobot+Roomba+980+Front+Caster+Wheel+Replacement/100164 | iRobot Roomba 980 Front Caster Wheel Replacement (2 steps) | read in full |
| `scanners/visioneer/onetouch_7400_usb` | https://www.ifixit.com/Guide/Visioneer+OneTouch+7400+USB+Motherboard+Replacement/20217 | Visioneer OneTouch 7400 USB Motherboard Replacement (7 steps) | read in full |
| `scanners/visioneer/onetouch_7400_usb` | https://www.ifixit.com/Guide/Visioneer+OneTouch+7400+USB+Sensor+Bar+Replacement/20226 | Visioneer OneTouch 7400 USB Sensor Bar Replacement (16 steps) | read in full |
| `scanners/visioneer/onetouch_7400_usb` | https://www.ifixit.com/Guide/Visioneer+OneTouch+7400+USB+Motor+Replacement/20218 | Visioneer OneTouch 7400 USB Motor Replacement (7 steps) | read in full |
| `screens/acer/x191` | https://www.ifixit.com/Guide/Acer+X191+monitor+Powerboard+and+Logicboard+shield+Replacement/134128 | Acer X191 monitor Powerboard and Logicboard shield Replacement (19 steps) | read in full |
| `screens/acer/x191` | https://www.ifixit.com/Guide/Acer+X191+monitor+Display+Assembly+Replacement/134126 | Acer X191 monitor Display Assembly Replacement (14 steps) | read in full |
| `screens/hp/zr24w` | https://www.documents.philips.com/doclib/enc/10744542/ZR24_Disassembly.pdf | HP Product End-of-Life Disassembly Instructions, ZR24w (7 pages). Page numbers are PDF pages | read in full, stored in `manuals/` |
| `set_top_boxes/tivo/premiere_xl4` | https://www.ifixit.com/Guide/TiVo+Premiere+XL4+Motherboard+Replacement/115323 | TiVo Premiere XL4 Motherboard Replacement (16 steps) | read in full |
| `set_top_boxes/tivo/premiere_xl4` | https://www.ifixit.com/Guide/TiVo+Premiere+XL4+Hard+Drive+Replacement/115326 | TiVo Premiere XL4 Hard Drive Replacement (7 steps) | read in full |
| `set_top_boxes/tivo/premiere_xl4` | https://www.ifixit.com/Guide/TiVo+Premiere+XL4+Power+Supply+Replacement/115325 | TiVo Premiere XL4 Power Supply Replacement (8 steps) | read in full |
| `set_top_boxes/tivo/premiere_xl4` | https://www.ifixit.com/Guide/TiVo+Premiere+XL4+Fan+Replacement/115317 | TiVo Premiere XL4 Fan Replacement (6 steps) | read in full |
| `smart_displays/amazon/echo_show_8_3rd_gen` | https://www.ifixit.com/Guide/Amazon+Echo+Show+8+3rd+Gen+Power+Board+Replacement/178369 | Amazon Echo Show 8 3rd Gen Power Board Replacement (4 steps) | read in full |
| `smart_displays/amazon/echo_show_8_3rd_gen` | https://www.ifixit.com/Guide/Amazon+Echo+Show+8+3rd+Gen+Speaker+Replacement/179072 | Amazon Echo Show 8 3rd Gen Speaker Replacement (10 steps) | read in full |
| `smart_displays/amazon/echo_show_8_3rd_gen` | https://www.ifixit.com/Guide/Amazon+Echo+Show+8+3rd+Gen+Motherboard+Replacement/179248 | Amazon Echo Show 8 3rd Gen Motherboard Replacement (13 steps) | read in full |
| `smart_displays/amazon/echo_show_8_3rd_gen` | https://www.ifixit.com/Guide/Amazon+Echo+Show+8+3rd+Gen+Volume+Buttons+Replacement/179344 | Amazon Echo Show 8 3rd Gen Volume Buttons Replacement (15 steps) | read in full |
| `smart_displays/amazon/echo_show_8_3rd_gen` | https://www.ifixit.com/Guide/Amazon+Echo+Show+8+3rd+Gen+Display+Assembly+Replacement/179345 | Amazon Echo Show 8 3rd Gen Display Assembly Replacement (17 steps) | read in full |
| `smartwatches/samsung/galaxy_watch_46mm` | https://www.ifixit.com/Teardown/Samsung+Galaxy+Watch+Teardown/117519 | Samsung Galaxy Watch Teardown (20 steps) | read in full |
| `smartwatches/samsung/galaxy_watch_46mm` | https://www.ifixit.com/Guide/Samsung+Galaxy+Watch+Motherboard+Replacement/125277 | Samsung Galaxy Watch Motherboard Replacement (12 steps) | read in full |
| `smartwatches/samsung/galaxy_watch_46mm` | https://www.ifixit.com/Guide/Samsung+Galaxy+Watch+Battery+Replacement/125276 | Samsung Galaxy Watch Battery Replacement (13 steps) | read in full |
| `smartwatches/samsung/galaxy_watch_46mm` | https://www.ifixit.com/Guide/Samsung+Galaxy+Watch+Display+Replacement/136568 | Samsung Galaxy Watch Display Replacement (9 steps) | read in full |
| `thermometers/timex/tx5020` | https://www.ifixit.com/Teardown/Timex+TX5020+LCD+Electronic+Thermometer+Teardown/34392 | Timex TX5020 LCD Electronic Thermometer Teardown (8 steps) | read in full |
| `ups/apc/back_ups_pro_1000_s` | https://www.ifixit.com/Teardown/APC+Back-UPS+Pro+1000+S+Teardown/194060 | APC Back-UPS Pro 1000 S Teardown (10 steps) | read in full |
| `vacuum_cleaners/dyson/dc56` | https://www.ifixit.com/Guide/Dyson+DC56+Motor+Replacement/98529 | Dyson DC56 Motor Replacement (10 steps) | read in full |
| `vacuum_cleaners/dyson/dc56` | https://www.ifixit.com/Guide/Dyson+DC56+Battery+Replacement/98527 | Dyson DC56 Battery Replacement (7 steps) | read in full |
| `vacuum_cleaners/dyson/dc56` | https://www.ifixit.com/Guide/Dyson+DC56+Dust+Bin+Replacement/98531 | Dyson DC56 Dust Bin Replacement (7 steps) | read in full |
| `vacuum_cleaners/dyson/dc56` | https://www.ifixit.com/Guide/Dyson+DC56+Cyclone+Replacement/98528 | Dyson DC56 Cyclone Replacement (11 steps) | read in full |
| `vacuum_cleaners/dyson/dc56` | https://www.ifixit.com/Guide/Dyson+DC56+Attachments+Replacement/98532 | Dyson DC56 Attachments Replacement (11 steps) | read in full |
| `electric_scooters/segway/ninebot_max` | https://joeybabcock.me/blog/electric-scooters/ninebot-max-g30-how-to-upgrade-gen-1-motor-to-gen-2/ | Rear wheel with motor | read in full |
| `electric_scooters/segway/ninebot_max` | https://joeybabcock.me/wiki/Ninebot_Max_G30_Replace_Dashboard | Dashboard | read in full |

Read, not used: goughlui.com teardowns of the A&D UA-651SL and Transtek LS810 and epanorama.net on the Omron M6 (home blood pressure monitors, no steps for board and pump), shareyourrepair.com on the APC ES 500 (alarm only), iFixit 166671 (Toloco EM26, battery not shown), 128135 (Mini Maglite, LED stays in), 153851 (Dyson V10, motor stays closed). Timed out or refused: edn.com, ednasia.com, techrepublic.com.
