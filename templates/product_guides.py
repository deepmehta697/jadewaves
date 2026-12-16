"""Evidence-grounded buyer guides for the remaining core product families.

The dates record the source review and authorized first release. Routine builds
must not advance publication or modification dates.
"""

GUIDE_SOURCE_DATE = "2026-10-13"
GUIDE_PUBLICATION_DATE = "2026-10-13"

PRODUCT_GUIDES = [
    {
        "slug": "silica-flour-mesh-micron-grade-selection-guide",
        "title": "Silica Flour: How to Specify Mesh, Chemistry, and a Trial Grade",
        "eyebrow": "Silica Flour / Powder Grade Selection",
        "summary": "Prepare a silica flour RFQ that connects powder sizing, chemistry, and your ceramic, coating, or filler trial.",
        "marquee_title": "Specifying Silica Flour",
        "seo_title": "Silica Flour Mesh and Grade Selection Guide | Jade Waves",
        "meta_description": "Specify silica flour mesh or micron grading, chemistry, sample documents, trial acceptance, and packing before requesting a bulk quotation.",
        "product_slug": "silica-flour",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Give the powder grade a process brief",
                "body": "The silica flour range lists 80, 300, and 500 mesh options and custom micron grading. Start an inquiry with the intended use and feed form so the supplier can discuss a particular powder grade. A coating formulation and a ceramic body need their own trial brief, even when both inquiries say silica flour.",
                "points": [
                    "State the application, current powder specification, and the reason for evaluating a new grade.",
                    "Identify whether you want one listed mesh option or a defined micron distribution.",
                    "Share the powder attributes your process will actually assess, such as appearance, dispersion, or residue.",
                ],
            },
            {
                "heading": "Make the size requirement measurable",
                "body": "Put the required sizing report in the RFQ alongside the grade name. Ask how the mesh designation is measured and which sieve or particle-size method will support the offered powder. If your existing specification is in microns, request the supplier's measured distribution for that basis.",
                "points": [
                    "Write the sieve designation and required passing or retained limits, where your process uses sieve acceptance.",
                    "For a micron specification, name the distribution measures and test method you require.",
                    "Ask for a report tied to the proposed sample and agree which size result will govern acceptance.",
                ],
            },
            {
                "heading": "Read chemistry as a grade reference",
                "body": "The current Grade A parameter sheet reports SiO2 at 99.04% and Fe2O3 at 0.02%; Grade B reports SiO2 at 98.87% and Fe2O3 at 0.02%. Compare the identified sheet and sample. Grade A physical LOI (0.47%) and chemical LOI (0.36%) are separately reported; agree the method and acceptance basis rather than selecting one without context.",
                "points": [
                    "List your required SiO2 and impurity limits, including Fe2O3 where it is part of your acceptance brief.",
                    "Confirm how whiteness and moisture will be reported if your formulation requires those checks.",
                    "Request the selected grade's TDS and sample results; the published sample COA is a representative reference.",
                ],
            },
            {
                "heading": "Carry the approved trial into the order",
                "body": "Record the sample identifier, powder size, chemistry basis, and trial outcome together. Before ordering bulk material, turn the accepted trial into a written specification with agreed sampling and document requirements. The listed packing options are 50 kg and jumbo bags; confirm the format against your powder handling setup.",
                "points": [
                    "Define trial quantity and the process observations that determine approval.",
                    "Ask how the trial grade will be identified in the quotation, order, and lot documentation.",
                    "Specify bag size, unloading needs, destination, quantity, and the required dispatch window in the RFQ.",
                ],
            },
        ],
        "questions": [
            "Which offered powder grade matches our mesh or micron specification?",
            "Can you provide the size report and method for the proposed sample?",
            "Which chemistry, whiteness, and moisture limits can be confirmed for this grade?",
            "What sample and lot documents will support our agreed acceptance checks?",
            "Can the quotation identify our approved trial grade and required packing?",
        ],
    },
    {
        "slug": "bentonite-application-grade-trial-checklist",
        "title": "Bentonite Grade Selection: Build an Application-Specific Trial Brief",
        "eyebrow": "Bentonite / Application and Trial Checks",
        "summary": "Specify the bentonite application, grade direction, test conditions, and sample checks before comparing quotations.",
        "marquee_title": "Bentonite Trial Checklist",
        "seo_title": "Bentonite Grade and Trial Checklist | Jade Waves Enterprise",
        "meta_description": "Prepare a bentonite RFQ covering sodium or calcium grade, application, test conditions, reference values, sample approval, and repeat-order checks.",
        "product_slug": "bentonite",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Name the application before the grade",
                "body": "The bentonite portfolio lists sodium, calcium, and application-specific grades, with uses including drilling, foundry, sealing, and absorbent systems. Give the supplier a specific application brief and ask which offered grade should enter the trial. Confirm the exact form being proposed as well as the grade name.",
                "points": [
                    "Describe the process and the function the bentonite must perform.",
                    "State any existing sodium or calcium grade requirement and ask the supplier to identify the offered material.",
                    "For a specialized application, request a matching technical sheet instead of relying on the broad portfolio description.",
                ],
            },
            {
                "heading": "Clarify the conditions behind a reported value",
                "body": "The drilling and piling TDS lists moisture at 14% maximum, liquid limit at 450% minimum, gel index at 60 mL minimum, and Marsh funnel viscosity at 50 seconds minimum. These values do not qualify foundry or absorbent grades. The product record also names pH at a 2% suspension. Ask the supplier to confirm the applicable grade, units, methods, and preparation conditions before adopting any of these as acceptance limits.",
                "points": [
                    "Request units and test methods for liquid limit, gel index, and any filtrate-loss requirement.",
                    "For slurry trials, record the concentration, preparation sequence, water used, and measurement timing in your test brief.",
                    "Ask which reference parameters will be measured for the proposed sample and each ordered lot.",
                ],
            },
            {
                "heading": "Use an application-specific acceptance sheet",
                "body": "Make the trial answer a defined buying question. For a drilling or civil slurry, your team can specify the required slurry checks. For foundry, sealing, or absorbent work, ask the process owner to set the relevant evaluation. Request grade-specific evidence for that discussion; the drilling and piling TDS is not a foundry or absorbent approval.",
                "points": [
                    "Have the process owner list the measurements and observations required for approval.",
                    "Record the sample identifier, offered grade, form, and preparation conditions with the results.",
                    "Resolve missing results or unclear methods before deciding whether the trial is suitable for repeat ordering.",
                ],
            },
            {
                "heading": "Put grade control into the RFQ",
                "body": "The listed packing options are 50 kg and jumbo bags. Send the required quantity, destination, packing, and trial timeline with the technical brief. Ask how the selected grade and accepted sample will be referenced in the commercial offer and what evidence will be available before dispatch.",
                "points": [
                    "Confirm the supplied form and any particle-size requirement in writing.",
                    "Agree the order specification, sampling basis, and treatment of results outside an agreed limit.",
                    "Request confirmation of packing, document requirements, and timing for both the trial and planned repeat quantity.",
                ],
            },
        ],
        "questions": [
            "Which sodium, calcium, or application-specific grade are you proposing?",
            "Which reference values apply to that grade, and what are their units and methods?",
            "What preparation conditions should accompany our slurry or application trial?",
            "Can sample results be tied to the material offered in the quotation?",
            "Which lot checks and documents can be agreed before bulk dispatch?",
        ],
    },
    {
        "slug": "kaolin-china-clay-brightness-fineness-buyer-guide",
        "title": "Kaolin and China Clay: Specify Brightness, Form, and Trial Checks",
        "eyebrow": "Kaolin / China Clay / Buyer Specification",
        "summary": "Connect china clay form, reported whiteness, chemistry, and particle checks to your ceramic, coating, or filler evaluation.",
        "marquee_title": "Specifying Kaolin and China Clay",
        "seo_title": "Kaolin China Clay Grade Selection Guide | Jade Waves",
        "meta_description": "Specify kaolin or china clay form, brightness method, chemistry, particle checks, and trial acceptance for ceramics, coatings, paper, and fillers.",
        "product_slug": "kaolin--china-clay",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Use one name and one supplied form in the RFQ",
                "body": "The portfolio identifies this material as Kaolin (China Clay) and lists lumps and powder. Refer to that product name when requesting the grade, then state the form your production route requires. Ask the supplier to identify any processing description that is essential to your specification.",
                "points": [
                    "State whether the inquiry is for ceramics, coatings, paper, or an industrial filler application.",
                    "Specify lumps or powder and any size or preparation requirements for receiving the material.",
                    "Include the current grade specification and the trial objective so the offered material can be compared on your buying basis.",
                ],
            },
            {
                "heading": "Ask what the whiteness figures describe",
                "body": "The published product record reports whiteness at 86.17 and L* at 94.48. Treat those as separately named reference measurements and request their methods and sample preparation. The main China Clay sample and MIX-82 results are separate references. Request measured optical results and the exact sample identity if your approval depends on them.",
                "points": [
                    "Name the whiteness or brightness measurement and minimum result required by your process.",
                    "Ask whether the offered grade's optical report uses the same method as your existing specification.",
                    "For ceramic trials, include the buyer's required firing and appearance evaluation in the approval plan.",
                ],
            },
            {
                "heading": "Pair chemistry with particle checks",
                "body": "Published reference values include Fe2O3 at 0.29% and Al2O3 at 37.01%. The China Clay sheet also reports 0.13% residue at 240# after two minutes of grinding, which is a preparation-specific result rather than a universal supplied-powder specification. Ask which chemistry limits and particle test conditions apply to the supplied form being quoted, then obtain results for the proposed sample.",
                "points": [
                    "List the SiO2, Al2O3, Fe2O3, or other chemistry checks your approval process requires.",
                    "If using the residue reference, ask for the sieve designation, units, grinding preparation, and test method.",
                    "For powder, request the size or residue report required by your formulation and confirm how moisture will be checked.",
                ],
            },
            {
                "heading": "Approve the grade against your formulation",
                "body": "Keep the material sample and its documentation linked to the trial record. Define which formulation or production conditions your team will use and what results permit approval. Confirm the available bag format in the quotation; the product reference lists 50 kg and jumbo bag packing.",
                "points": [
                    "Record sample identity, form, optical method, and particle report alongside the trial outcome.",
                    "Write the required repeat-order limits and request the supplier's confirmation for the selected grade.",
                    "Include quantity, receiving setup, destination, and the required document set in the RFQ.",
                ],
            },
        ],
        "questions": [
            "Which kaolin or china clay grade and supplied form match our application?",
            "What methods support the reported whiteness and L* values?",
            "Can you provide chemistry and particle results for the proposed sample?",
            "What conditions and units apply to the published residue reference?",
            "Which agreed grade checks will be documented for repeat orders?",
        ],
    },
    {
        "slug": "talc-powder-mesh-brightness-rfq-guide",
        "title": "Talc Powder Buying Guide: Specify Mesh, Brightness, and Grade Evidence",
        "eyebrow": "Talc / Powder and Formulation Checks",
        "summary": "Prepare a talc inquiry around powder size, optical requirements, composition, and the evidence needed for your industrial trial.",
        "marquee_title": "Talc Powder RFQ Guide",
        "seo_title": "Talc Powder Mesh and Brightness Buying Guide | Jade Waves",
        "meta_description": "Prepare a talc powder RFQ with application, mesh or particle distribution, brightness method, chemistry requirements, trial checks, and packing.",
        "product_slug": "talc",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Identify the industrial use and powder form",
                "body": "The product portfolio lists talc powder for plastics, coatings, ceramics, rubber, and other industrial fillers. Application-specific mesh sizes are part of the buying brief. State the exact intended use and ask the supplier to identify the powder grade proposed for your trial.",
                "points": [
                    "Describe the formulation or production route and why the current grade is being reviewed.",
                    "Specify powder when that is the required feed form; the broader TDS also describes chips and lumps.",
                    "List any application-specific qualification or documentation your organization requires before accepting a sample.",
                ],
            },
            {
                "heading": "Request a size report beyond the grade label",
                "body": "The website refers to various grain or mesh sizes without a fixed particle distribution for every talc grade. Ask for the measured size information that supports the offered powder and agree how your size requirement will be expressed in the quotation.",
                "points": [
                    "State the mesh and sieve acceptance basis or the micron distribution required by your specification.",
                    "Ask for the test method, sample identifier, and report for the powder you will evaluate.",
                    "Put any residue, moisture, or handling checks required by your process into the sample evaluation sheet.",
                ],
            },
            {
                "heading": "Confirm brightness and composition separately",
                "body": "The talc reference sheet lists brightness at 90%, while the product record describes high whiteness and grade-related MgO and SiO2 checks. Request the optical method and the selected grade's composition report. A representative brightness entry is a discussion reference until the offered grade and required limits are confirmed.",
                "points": [
                    "Identify the brightness or whiteness method and acceptance level used by your formulation team.",
                    "Ask for MgO, SiO2, and any other composition results included in your buying specification.",
                    "Request the evidence needed for your intended use and have your approval team review any missing qualification checks.",
                ],
            },
            {
                "heading": "Translate the formulation trial into an order specification",
                "body": "Agree the test formulation and observations before evaluating the sample. Retain the sample identity, particle report, optical report, and process results together. The current product packing reference is jumbo bags, while the older TDS also lists 50 kg bags. Ask the supplier to confirm the offered format and documents for the selected grade.",
                "points": [
                    "Have the process owner define the formulation trial and the criteria for approval.",
                    "Record the approved powder grade and request confirmation of the limits intended for repeat supply.",
                    "Send required quantity, destination, bag format, unloading needs, and timing with the RFQ.",
                ],
            },
        ],
        "questions": [
            "Which talc powder grade is proposed for our industrial application?",
            "Can you share measured particle results and the sizing method?",
            "What brightness method and composition report apply to this grade?",
            "Which application-specific qualification documents are available for review?",
            "Can the quotation reference the approved sample and our acceptance limits?",
        ],
    },
    {
        "slug": "industrial-salt-purity-grain-size-buyer-guide",
        "title": "Industrial Salt Buying Guide: Purity, Grain Size, and Grade Confirmation",
        "eyebrow": "Industrial Salt / Grade and RFQ Checks",
        "summary": "Define the industrial salt grade, impurity checks, grain specification, and documentation before comparing bulk supply offers.",
        "marquee_title": "Industrial Salt Grade Checks",
        "seo_title": "Industrial Salt Purity and Grain Size Guide | Jade Waves",
        "meta_description": "Prepare an industrial salt RFQ covering NaCl, moisture, iodine requirement, grain size, selected-grade evidence, packing, and acceptance checks.",
        "product_slug": "salt",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "State the industrial application and grade",
                "body": "The salt portfolio includes industrial salt, Salt Brine, salt tablets, PDV Salt, coarse salt, double refined salt, triple refined salt and iodized/non-iodized grades. For an industrial RFQ, identify the process and request the specific grade being offered. The portfolio's grade names are starting points; the quotation should state the material and requirements for your own use.",
                "points": [
                    "Describe the chemical, water-treatment, utility, or other industrial application.",
                    "State whether your specification requires non-iodized material and how that requirement will be verified.",
                    "If the intended use involves food or consumption, provide its separate qualification requirements and request supporting evidence for that use.",
                ],
            },
            {
                "heading": "Turn the purity reference into a complete specification",
                "body": "The published reference grade lists NaCl at 99.00% minimum and moisture at 0.2% maximum. Ask whether those values apply to the selected industrial grade, what reporting basis is used, and which additional impurity results your process requires. Keep reference data and the confirmed order limits clearly identified.",
                "points": [
                    "Specify the required NaCl result, reporting basis, and test method.",
                    "Include moisture and any named impurity limits from your process or equipment specification.",
                    "Request selected-grade sample results; the published sample COA is a representative buyer reference.",
                ],
            },
            {
                "heading": "Write the grain requirement for your receiving system",
                "body": "The product's booking checklist includes grain size, but it does not publish one size distribution for every salt grade. Put the required crystal or grain range into the RFQ and ask for a sieve report for the material being proposed. Include any handling observations your receiving team wants to check in a trial.",
                "points": [
                    "Specify the sieve limits or size range and tolerances required for the intended use.",
                    "Ask how fines, oversize material, and moisture will be reported if these are acceptance items.",
                    "Confirm whether the offered sample and planned bulk order use the same selected grade and size basis.",
                ],
            },
            {
                "heading": "Agree acceptance and packing before bulk supply",
                "body": "Use the sample review to settle the agreed chemistry and grain specification. The listed packing options are 50 kg and jumbo bags. Ask your receiving team to confirm the bag format, then request the selected grade, sampling basis, and required documents in the commercial offer.",
                "points": [
                    "Retain the sample identifier, measured results, and approved limits with the order record.",
                    "Confirm how iodine requirements and other application-specific checks will appear in the documentation.",
                    "Send quantity, destination, unloading setup, packing, and delivery timing with the technical RFQ.",
                ],
            },
        ],
        "questions": [
            "Which industrial salt grade and grain range are included in the offer?",
            "What NaCl reporting basis and impurity results apply to that grade?",
            "How will our moisture and iodine requirements be confirmed?",
            "Can you provide selected-grade sample results and the sieve report?",
            "Which agreed checks and documents will accompany the bulk order?",
        ],
    },
    {
        "slug": "fly-ash-technical-documents-trial-acceptance-guide",
        "title": "Fly Ash Buying Guide: Technical Evidence, Mix Trials, and Acceptance",
        "eyebrow": "Fly Ash / Cement and Concrete Buyer Checks",
        "summary": "Build a fly ash buying brief around your project requirements, selected-material reports, trial plan, and receiving checks.",
        "marquee_title": "Fly Ash Trial and Acceptance",
        "seo_title": "Fly Ash Technical Evidence and Trial Guide | Jade Waves",
        "meta_description": "Review fly ash reference chemistry, required technical reports, project acceptance criteria, mix trials, and packing before a bulk quotation.",
        "product_slug": "fly-ash",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Start with the project acceptance brief",
                "body": "The fly ash portfolio lists cement, concrete, blocks, roads, and infrastructure applications. State the exact intended use and provide the material requirements set by your project or production team. Ask the supplier to identify the offered fly ash and the reports available for that material.",
                "points": [
                    "Name the application and proposed evaluation, including any replacement target your team wants to trial.",
                    "Provide the required material standard, classification, and project-specific acceptance criteria where applicable.",
                    "Ask for evidence against each required criterion before approving the material for a project.",
                ],
            },
            {
                "heading": "Distinguish published chemistry from acceptance evidence",
                "body": "Published reference figures include SiO2 at 55.13%, Al2O3 at 24.45%, loss on ignition below 1%, and residue on a 45 micron sieve below 12%. Use these to frame technical questions. Request the applicable test methods and selected-material results needed to assess your specification; project approval should be based on the required evidence.",
                "points": [
                    "Ask which source or grade the reference figures describe and which material is included in the offer.",
                    "Request the chemistry, loss-on-ignition, and fineness reports your acceptance brief requires.",
                    "Identify any missing performance or classification evidence and have your technical team review it before ordering.",
                ],
            },
            {
                "heading": "Define the production or mix trial",
                "body": "For cement, concrete, or block evaluation, have the responsible technical team define the trial formulation, conditions, and approval criteria. Ask for a sample linked to the proposed supply and record its identity with the trial results. Confirm any performance requirement through that evaluation and its supporting documentation.",
                "points": [
                    "Agree the trial quantity, mix or process conditions, and measurements to be recorded.",
                    "Have the buyer's technical team set any strength, workability, or other performance checks and their assessment timing.",
                    "Write the approved material basis and the evidence required for subsequent lots after the trial is reviewed.",
                ],
            },
            {
                "heading": "Specify the receiving and dispatch arrangement",
                "body": "The product record lists dry and bulk fly ash with a current packing reference of jumbo bags. The TDS also lists 50 kg bags. Clarify whether the inquiry means loose bulk handling or bagged material and confirm the offered arrangement. Historical sample COAs do not establish current lot acceptance; agree the required lot documents separately.",
                "points": [
                    "Describe the unloading and storage arrangement and request confirmation of the supplied form and packing.",
                    "Agree the sampling basis, required pre-dispatch reports, and receiving checks.",
                    "Include quantity, destination, required schedule, and the process for resolving an out-of-limit result in the buying brief.",
                ],
            },
        ],
        "questions": [
            "Which fly ash source or grade is being offered for our project?",
            "What reports support our required standard, classification, and acceptance criteria?",
            "Can the proposed sample be identified against the planned supply?",
            "Which reports and lot checks can be agreed after our technical trial?",
            "Is the offer for loose bulk material or a confirmed bagged packing format?",
        ],
    },
    {
        "slug": "copper-slag-grit-size-blasting-trial-guide",
        "title": "Copper Slag for Blasting: Grit Sizing and Trial Acceptance Checks",
        "eyebrow": "Copper Slag / Abrasive Blasting Specification",
        "summary": "Prepare a copper slag abrasive inquiry around the grit distribution, required surface result, trial conditions, and grade evidence.",
        "marquee_title": "Copper Slag Blasting Trial",
        "seo_title": "Copper Slag Grit Size and Blasting Trial Guide | Jade Waves",
        "meta_description": "Specify copper slag grit distribution, reference properties, blasting trial conditions, surface acceptance, and lot documents before bulk buying.",
        "product_slug": "copper-slag",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Describe the surface preparation requirement",
                "body": "The copper slag portfolio lists abrasive blasting and surface preparation among its applications. For a blasting inquiry, send the workpiece or surface description, the required preparation result, and the equipment your team will use. Ask the supplier to identify the proposed grit grade for that trial.",
                "points": [
                    "State the surface condition and the project requirements for cleanliness and surface profile.",
                    "Provide the equipment and operating details that your blasting team considers necessary for grade selection.",
                    "Ask which selected-grade documents are available against your project's abrasive requirements.",
                ],
            },
            {
                "heading": "Request the actual sieve distribution",
                "body": "Listed size options run from 4.00-3.00 mm through smaller fractions including 1.00-0.50 mm, 0.50-0.212 mm, and 0.212 mm and below. These are portfolio options. Request the offered grade's sieve distribution and agree the allowed fractions instead of selecting a grit solely from a size label.",
                "points": [
                    "Name the required size range and permitted retained or passing fractions.",
                    "Ask for the sieve method and results linked to the proposed trial sample.",
                    "Include any fines, oversize, moisture, or other checks required by your project specification.",
                ],
            },
            {
                "heading": "Confirm properties against the selected grade",
                "body": "The published product reference reports Mohs hardness of 6.0-7.0, specific gravity of 3.51, and angular granules. Use these as reference properties and ask which measurements apply to the grit being quoted. Request the test evidence required for your job before approving the abrasive.",
                "points": [
                    "List the hardness, density, composition, or other properties your acceptance brief requires.",
                    "Ask for methods and results for any conductivity or chemical checks required by the project.",
                    "Have the responsible project team review the material documentation against its operating and handling requirements.",
                ],
            },
            {
                "heading": "Measure the trial and agree repeat-order controls",
                "body": "Plan a trial with your blasting team and document the operating conditions alongside the sample identifier. Record the achieved surface result using the project's agreed inspection method. The current product packing reference is jumbo bags, while the older TDS also lists 50 kg bags. Confirm the offered packing and lot documentation in the quotation.",
                "points": [
                    "Agree the trial area, grit quantity, equipment conditions, and inspection criteria before starting.",
                    "Record surface profile and cleanliness results, and any consumption or handling observations your team needs for approval.",
                    "Carry the accepted grit distribution, required reports, quantity, destination, and bag format into the bulk RFQ.",
                ],
            },
        ],
        "questions": [
            "Which copper slag grit grade is proposed for our surface requirement?",
            "Can you share its sieve distribution and the sample identifier?",
            "Which property and test reports are available for our project specification?",
            "What grade checks can be documented for the agreed bulk order?",
            "Can the offer state the accepted grit basis, packing, and dispatch documents?",
        ],
    },
    {
        "slug": "rubber-granules-material-size-surface-system-guide",
        "title": "Rubber Granules Buying Guide: Material, Size, and Surface-System Checks",
        "eyebrow": "Rubber Granules / Surface-System Buyer Checks",
        "summary": "Define rubber granule material, grading, and the system-level evidence your turf, sports, or flooring project requires.",
        "marquee_title": "Rubber Granules Buyer Checks",
        "seo_title": "Rubber Granules Material and Size Buying Guide | Jade Waves",
        "meta_description": "Prepare a rubber granules RFQ covering material identity, particle grading, color, sample evaluation, surface-system evidence, and packing.",
        "product_slug": "rubber-granules",
        "date_published": GUIDE_PUBLICATION_DATE,
        "date_modified": GUIDE_SOURCE_DATE,
        "sections": [
            {
                "heading": "Identify the material for the intended system",
                "body": "The portfolio lists SBR rubber granules, crumb rubber, and application-specific grades for artificial turf, sports surfaces, playground flooring, and construction systems. Ask the supplier to identify the actual material being proposed, then provide the requirements set by your system designer or installer.",
                "points": [
                    "State whether the material is intended for infill, a bound surface layer, or another specified system.",
                    "Request the material type, composition description, and any color requirement in the offer.",
                    "Ask the supplier to confirm available grades for your brief; the portfolio does not publish a fixed composition for every option.",
                ],
            },
            {
                "heading": "Specify a distribution and receiving checks",
                "body": "The product reference asks buyers to define particle size, material type, cleanliness, and moisture condition. It does not list a universal granule size. Send the required grading and ask for a sample and measured distribution for the proposed material.",
                "points": [
                    "Write the size range, sieve basis, and permitted fines or oversize fractions required by the system specification.",
                    "Request confirmation of the proposed moisture and cleanliness checks, including any named contaminants in your specification.",
                    "Agree how the sample will be identified and which measurements will be checked when material is received.",
                ],
            },
            {
                "heading": "Request the evidence required for the completed surface",
                "body": "Give the supplier the project's material and testing requirements and ask what supporting documents are available. For turf, sports, or playground work, have the responsible designer confirm the approval requirements for the intended complete surface system. Assess the submitted evidence against that project brief before selecting a material.",
                "points": [
                    "Ask whether reports identify the offered granule material and the system or sample that was tested.",
                    "Have the project team define any required performance, composition, environmental, or handling documentation.",
                    "Confirm which evidence concerns the granules and which approval checks must be completed for your installed surface.",
                ],
            },
            {
                "heading": "Connect the sample review to bulk acceptance",
                "body": "Use a sample evaluation defined by your installer or technical team. Record material identity, grading, color, and the results needed for approval. The listed packing basis is 50 kg or jumbo bags; ask the supplier to confirm the offered format and the documentation that will identify repeat supply.",
                "points": [
                    "For a bound system, have the system owner specify the trial components and evaluation conditions.",
                    "For infill, have the system owner set the receiving and installation checks required for the intended use.",
                    "Put the approved material, grading, required documents, quantity, destination, and packing into the RFQ.",
                ],
            },
        ],
        "questions": [
            "What material type and composition are included in the proposed grade?",
            "Can you provide a sample and measured grading for our required size range?",
            "Which moisture, cleanliness, and color checks can be confirmed?",
            "What reports identify this material against our surface-system requirements?",
            "How will the approved sample and required grade checks be referenced for bulk supply?",
        ],
    },
]

PRODUCT_GUIDE_SLUGS = [post["slug"] for post in PRODUCT_GUIDES]
