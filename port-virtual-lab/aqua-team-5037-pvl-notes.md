# Port Virtual Lab (`261127PVL`) — AQUA TEAM (`5037`) Operational Study Notes

Consolidated study and workflow notes from **Port Virtual Lab (Escola Europea - Intermodal Transport)** (`Click & Cargo ERP v4.104.0`), synthesizing **Treball_Port_Info**, **Aqua_Team_5037_Common_Work_File_V2**, and the **Electronic Trade Documents & eBL Masterclass**.

---

## 1. Team & Corridor Baseline
- **Delegation / Forwarder Role:** `PLAYFORWARDING FUAB — HOSPITALET DE LLOBREGAT` (Correspondent: `PLAY FORWARDING BARCELONA`)
- **Port Community & Corridors:** AQUA — **Port of Beirut (`LBBEY`)**
  - Imports into `LBBEY` from **Civitavecchia (`ITCVV`)** and **Barcelona (`ESBCN`)**
  - Exports to **Barcelona (`ESBCN` — JADE)**
- **Team Roles (`AQUA TEAM 5037`):** Supply Chain Operations Lead (Martí Pros) · Freight Forwarding Specialist (Cristina Pareja) · Logistics Risk Director (José Hipólito Baez)

---

## 2. Six-Stage Maritime FCL Logistic Chain (`Click & Cargo ERP`)

### Export Leg (Stages 01–03)
1. **Origin Prep & Commercial Offer:**
   - Pull inland pickup pricing via **Play Haulier** and ocean/port surcharges via **SDG Lines EMED**.
   - Complete Freight, FOB, Customs, and Inland Transport tabs in `Commercial Offers`, quote client with `× 1.2` sales margin markup, and pass **Med Trade System** `"Accepted"` gate.
2. **Export Customs & Port of Loading (POL):**
   - Convert offer (`Upload Arrow` → `Maritime Export`), generate Booking, Inland Container Transport Order, Export SAD / EUR-1, and port gate charges (`VGM`, `ISPS`, `THC`).
3. **Ocean Carriage & Pre-Alert Dispatch:**
   - Verify vessel, BAF/EU-ETS surcharges, **110% Play TT Circle** cargo insurance, Issue Master B/L (`MBL`) + House B/L (`HBL`), and transmit Pre-Alert to unlock the import leg.

### Import Leg & Customs (Stages 04–06)
4. **POD Arrival & DAP Import Offer:**
   - Calculate arrival charges, issue **DAP Quotation** where applicable, convert to `Maritime Import`, and send Pre-Arrival / Arrival Notices.
5. **Import Customs & H1 Valuation:**
   - Compute EU border **CIP/CIF customs value** (`VT270103` / `SI2600023` / `VT270107` workflows) and complete **H1 Simulator** XML/PDF clearance.
6. **On-Carriage & Closeout:**
   - Dispatch `Container Transport Order` to consignee (`Goods Delivery`), send execution proofs, and resolve **BOMB** incident flags (missing Master B/L, blank vessel names, or closed billing-period date mismatches).

---

## 3. Critical Pricing, Insurance & Multimodal Rules

- **Play TT Circle Cargo Insurance (Mandatory CIP Coverage):**
  - Under **CIP (Incoterms® 2020)**, **ICC (A)** (all-risk coverage) at **110% of cargo value** is mandatory (vs. basic third-party/ICC-C).
  - Example walkthrough: `€43,200` invoice value + `€1,291` ocean freight → `€121.80` (~`€122`) net premium cost → `× 1.2` markup = `€146` customer sale price. Attach policy confirmation quote as evidence.
- **Play Haulier Inland Transport ("Per Leg" Rule):**
  - The inland haulier calculator quotes **per leg** (one-way movement).
  - An FCL pickup requires **two legs**: (1) Empty container depot → Shipper warehouse, (2) Loaded container warehouse → Port terminal.
  - Always multiply the calculator output by **2** (e.g., 35 km route: `€225.50 × 2 = €451` cost → `€541` sale price).
- **Customs Clearance Export:** Charged per B/L (`€45` cost → `€54` sale in walkthrough benchmark).
- **Case `VT270103` Packaging Optimization (Plan B):** Re-optimizing pallet/carton load across `1,200 HP 240 G9` laptops under CIP saved **`4,205 kg`** and **`€895`** in transport/volume costs.
- **Airfreight & Rail Contingency Rules:**
  - **Airfreight (`CPT`, SDG Airlines):** Chargeable weight via IATA volumetric ratio (`CBM × 166.67` vs. gross weight) against carrier weight breakpoints; retrieve MAWB.
  - **Rail Freight (`COTIF-CIM / RID`):** Priced per wagon and per CIM Waybill across a 7-step ERP execution flow.

---

## 4. Electronic Trade Documents & the eBL Masterclass

Key takeaways from **Jaime Paz** *(Head of Customer Service Spain & Data CoE Lead, Ocean Network Express)*:
- **Structured Data vs. Static PDFs:** True digitalization replaces re-keyed PDF attachments with machine-readable API payloads across carriers, forwarders, customs, and banks.
- **Electronic Bill of Lading (eBL):** Preserves the three core B/L functions (receipt of goods, evidence of contract of carriage, and transferable document of title) via **exclusive control** mechanisms.
- **Global Legal & Standards Ecosystem:** **UNCITRAL MLETR**, **UK Electronic Trade Documents Act (ETDA)**, **ISO 5909**, **EU eFTI** (mandatory electronic freight transport information timeline targeting July 2027), and **DCSA** carrier eBL interoperability standards.

---

## 5. Session 5 & Final Presentation Blueprint (`AQUA TEAM` · Order #6)

- **Pitch Deck & Naming Rule:** `Playforwarding Commercial Pitch` (`AQUA TEAM_Final Presentation.pdf`/`.pptx`, 9 slides, 6-minute pitch split cleanly across Martí Pros, Cristina Pareja, and José Hipólito Baez; contact `aquafuab@playforwarding.com`).
- **9-Slide Flow:** Title (`Playforwarding`, Hospitalet delegation) → Identity/Verticals → Multimodal Services (Maritime FCL, Air CPT, Rail DAP, Customs H1/TARIC, 110% ICC-A) → `VT270103` Case (`1,200` HP laptops, `€480,000`) → Sustainable Decision & Cost/Time/Service Matrix → CO₂e Methodology (**GLEC v3.1/v3.2** & **ISO 14083**) → Digital Tooling (`Click & Cargo v4.104` vs. Python/AI proposals) → Client Value → Closing Pitch & KPIs.
