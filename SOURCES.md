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
| iFixit search | nothing for this model | none |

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
