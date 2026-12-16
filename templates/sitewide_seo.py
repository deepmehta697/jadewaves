"""Reviewed supplier intent, application guidance and sourced grade references.

No routes or catalogue identities are changed. Numeric evidence is attached to
an identified reference, never promoted to a universal shipment guarantee.
"""
from html import escape as e
from templates import salt_gallery

PRODUCTS = {}

def product(slug, title, h1, intro, grades, applications_title, applications, documents, supply, faqs, links, technical=()):
    PRODUCTS[slug] = dict(title=title, h1=h1, intro=intro, grades=grades,
        applications_title=applications_title, applications=applications,
        documents=documents, supply=supply, faqs=faqs, links=links, technical=list(technical))

product('bentonite', 'Sodium & Calcium Bentonite Supplier from India',
 'Sodium & Calcium Bentonite Supplier from India',
 'Jade Waves is a bentonite supplier and exporter from India. Discuss sodium bentonite, calcium bentonite and application-specific powder grades for foundry, drilling, piling and absorbent requirements.',
 [('Sodium Bentonite', 'For sodium bentonite supply from India, specify swelling capacity, viscosity, fluid loss and the required test methods. Acceptance depends on the application and selected grade; the drilling reference below is not a specification for every sodium grade.'),
  ('Calcium Bentonite', 'For calcium bentonite supply from India, identify the end use, absorption or bonding requirement, fineness and moisture limits. Confirm any activation requirement separately; sodium and calcium grades are not interchangeable on a product name alone.')],
 'Bentonite for Foundries, Drilling and Absorbent Applications',
 [('Bentonite for Foundries', 'Assess bonding performance in the foundry sand system through an agreed trial. Share green strength, moisture, sand composition and casting requirements; drilling viscosity values do not establish foundry performance.'),
  ('Bentonite for Drilling and Piling', 'Bentonite for drilling fluids and bentonite for piling require a defined slurry preparation and test basis. Compare viscosity, pH, fluid loss, particle size and filter cake against the selected project specification.'),
  ('Bentonite for Cat Litter and Absorbent Applications', 'Share absorption, clumping, particle size, dust and moisture requirements. Evaluate a representative sample of the proposed absorbent grade; drilling and piling results do not demonstrate cat-litter suitability.')],
 'Bentonite Technical Data Sheets and COA', 'Bulk Bentonite Supply and Export',
 [('Can a bulk bentonite supplier use one specification for every grade?', 'No. As a bentonite powder supplier, we separate drilling, foundry and absorbent requirements. Agree the grade, preparation method and acceptance tests before ordering.'),
  ('Which bentonite technical specifications are published?', 'The bentonite technical data sheet gives drilling and piling reference values, including viscosity, moisture, particle size, pH and fluid loss. Swelling capacity and foundry bonding results need grade-specific confirmation.'),
  ('How do I qualify a bentonite exporter from India?', 'Share the end use, sodium or calcium requirement, quantity and destination. Review the relevant technical evidence and agree representative samples, packing and shipment terms.')],
 [('Bentonite grade selection and trial checklist','/blog/bentonite-application-grade-trial-checklist/'),('Bentonite technical data sheet for drilling and piling','/assets/tds/bentonite-technical-data-sheet.pdf')],
 ['Bentonite technical specifications','Bentonite technical data sheet','Swelling capacity','Viscosity','Moisture','Particle size','pH','Fluid loss','Bonding performance'])

product('silica-sand','Silica Sand Supplier & Exporter from India | Jade Waves','Silica Sand Supplier from India',
 'Jade Waves is an industrial silica sand supplier and exporter from India for glass manufacturing, water filtration, foundry and artificial turf requirements. Compare the selected grain size and chemistry before arranging bulk silica sand supply.',
 [('Silica Sand Grades & Specifications','Published grain options include 8, 16, 24, 30 and 50 mesh, with custom AFS/sizing discussed against your requirement. Specify the sieve method and distribution; the published sample reports AFS 42, which is not a universal limit for every grade.')],
 'Silica Sand for Industrial Applications',
 [('Silica Sand for Glass Manufacturing','Review SiO₂ and Fe₂O₃ limits together with grain distribution. The published range lists a 150–200 ppm Fe₂O₃ customization option for glass; availability and the actual lot result require confirmation before approval.'),
  ('Silica Sand for Water Filtration','Specify effective size, uniformity coefficient, sieve distribution, washing and system requirements. Evaluate the proposed filtration media against the filter design and any required approvals.'),
  ('Silica Sand for Foundries','When evaluating a foundry silica sand supplier, share the AFS target, distribution, binder system and casting requirements. Agree a sand-system trial rather than relying on chemistry alone.'),
  ('Silica Sand for Artificial Turf','Confirm grain size, shape, cleanliness and moisture against the turf-system specification. Coordinate sand infill selection with any rubber infill requirement.')],
 'Silica Sand Technical Documents','Bulk Silica Sand Supply and Export',
 [('What should a bulk silica sand supplier confirm before quotation?','Confirm the application, SiO₂ and iron limits, sieve distribution or AFS requirement, moisture, packing, quantity and destination. Published values are references for the identified material, not a guarantee for every size.'),
  ('Can I discuss silica sand for power plants?','Yes. Boiler bed material requires separate review of OEM sieve limits, fuel and ash chemistry, operating conditions and plant evaluation. Use the power plant application page to prepare that brief.'),
  ('How is silica sand export supply from India agreed?','Review a proposed grade and sample evidence first. Published packing is 50 kg or jumbo bags; agree the selected bag, shipment basis, documents and destination before ordering.')],
 [('Silica sand for power plants and boiler bed evaluation','/applications/silica-sand-for-power-plants/'),('Rubber granules for artificial turf infill','/products/rubber-granules/'),('Silica sand import specification checklist','/blog/silica-sand-import-checklist-glass-foundry-filtration/')],
 ['SiO2','Fe2O3','AFS','Moisture','8 mesh','16 mesh','24 mesh','30 mesh','50 mesh'])

product('quartz-sand-for-ceramics','Quartz Sand, Grits & Powder Supplier from India','Quartz Sand, Grits & Powder Supplier from India',
 'Jade Waves is a quartz sand supplier and exporter from India, with quartz grits and quartz powder for glass, engineered stone and industrial formulations. Compare form, chemistry, colour and sizing across the documented grades.',
 [('Quartz Sand, Grits and Powder Grades','Sand and grits are specified by grain distribution in millimetres; powder is specified by mesh, residue and the agreed sieve method. As a quartz grits and quartz powder supplier from India, we match the reference to the form being discussed.'),
  ('Quartz Grain Sizes and Powder Mesh Sizes','Grit options span 0.1–0.4, 0.3–0.7, 0.6–1.2, 1.2–2.5, 2.5–4.0 and 4.0–6.0 mm. Quartz powder 200 mesh, 325 mesh and 400 mesh is listed in the powder parameter sheet; confirm the selected mesh, sieve residue and required colour profile.')],
 'Quartz for Glass Manufacturing and Engineered Stone',
 [('Quartz Sand for Glass Manufacturing','Specify SiO₂, iron, alkali and grain-size limits for your batch formulation. A high purity quartz sand supplier should identify the grade and test basis; the purity figure alone does not establish glass suitability.'),
  ('Quartz Powder for Engineered Stone','Share the resin system, filler distribution, colour, moisture and processing requirements. Validate the proposed quartz powder and any grit blend in your formulation before bulk acceptance.'),
  ('Ceramic Manufacturing Requirements','For tiles, bodies and glazes, use the dedicated application guide for formulation review, firing trials and sample acceptance. This supplier page compares the wider product range and reference grades.')],
 'Quartz Technical Data Sheets','Quartz Export Supply from India',
 [('How do Q1 and Q2 quartz references differ?','The grits sheets share a SiO₂ reference above 99.0% but differ in colour and particle-count limits. Powder has its own Q1/Q2 colour profile; do not transfer the grits Q2 L value to powder.'),
  ('Can you discuss high purity quartz sand supply?','Share your numerical purity and impurity limits, analytical methods and application. We compare these with the identified material reference and agree any further evidence; the phrase high purity is not a universal grade certification.'),
  ('Are the Premium ceramic grits the same as the Q1/Q2 range?','They are separate published references. Confirm the exact grade, size and sample identification. Do not combine the Premium ceramic values with the general Q1/Q2 parameter sheets.')],
 [('Quartz sand for ceramics and tiles: evaluation and firing requirements','/applications/quartz-sand-for-ceramics-and-tiles/'),('Feldspar supplier from India: sodium and potassium grades','/products/feldspar/'),('Kaolin supplier from India: china clay references','/products/kaolin--china-clay/'),('Vietnam quartz procurement checklist','/blog/quartz-sand-supplier-india-vietnam-buyers-guide/')],
 ['Quartz powder 200 mesh','Quartz powder 325 mesh','Quartz powder 400 mesh','SiO2','Fe2O3','Whiteness','Sieve residue','Moisture','Loss on ignition'])

product('silica-flour','Silica Flour & Ground Silica Powder Supplier India','Silica Flour Supplier from India',
 'Jade Waves is a silica flour supplier and exporter from India for ceramics, paints, coatings and industrial fillers. Compare ground silica powder by mesh, chemistry and the Grade A or Grade B reference before sample evaluation.',
 [('Silica Flour Grades and Mesh Sizes','Silica flour 80 mesh, silica flour 300 mesh and silica flour 500 mesh are published form options. For micronized silica powder requirements, supply the particle distribution and test method rather than treating a mesh number as a complete micron specification.'),
  ('Ground Silica Powder and Granular Sand','Silica flour is a ground silica powder used where a finer filler is required. Granular silica sand is selected by a coarser grain distribution; the two cannot be substituted on SiO₂ content alone.')],
 'Silica Flour for Ceramics, Paints and Coatings',
 [('Silica Flour for Ceramics','Compare chemistry, iron, whiteness, fineness and firing behaviour in the intended body or glaze. Use an identified sample and an agreed formulation trial.'),
  ('Silica Flour for Paints and Coatings','Review particle distribution, dispersion, residue, colour and binder compatibility. A ground silica powder supplier should confirm the proposed grade and test basis before scale-up.')],
 'Silica Flour Technical Data Sheets','Bulk Silica Flour Export Supply',
 [('How do I select a silica flour mesh grade?','Define the application, required passing or residue, sieve standard and any particle-distribution limits. The 80, 300 and 500 mesh options need a grade-specific sample review.'),
  ('Are Grade A and Grade B results interchangeable?','No. The reference sheets report different chemistry and whiteness. Grade A also reports physical and chemical LOI separately; confirm the test basis and contract limit before using either value.'),
  ('What does a silica flour exporter from India need for a quote?','Share the mesh or micron requirement, chemistry and colour limits, trial or repeat quantity, packing and destination. Agree sample acceptance before commercial supply.')],
 [('Silica flour mesh and micron grade selection guide','/blog/silica-flour-mesh-micron-grade-selection-guide/'),('Silica sand supplier from India: granular forms','/products/silica-sand/'),('Quartz sand for ceramics and tile evaluation','/applications/quartz-sand-for-ceramics-and-tiles/')],
 ['Silica flour 80 mesh','Silica flour 300 mesh','Silica flour 500 mesh','Whiteness','Loss on ignition'])

product('feldspar','Sodium & Potassium Feldspar Supplier from India','Sodium & Potassium Feldspar Supplier from India',
 'Jade Waves is a feldspar supplier and exporter from India for ceramic, sanitaryware and glass requirements. Compare sodium feldspar and potassium feldspar in lump or powder form against your formulation and firing trial.',
 [('Sodium Feldspar — Soda Feldspar','For sodium feldspar supply from India, specify Na₂O, iron, fineness and the firing requirements. As a soda feldspar powder supplier, we review the selected grade rather than assuming it can replace potash feldspar directly.'),
  ('Potassium Feldspar — Potash Feldspar','For potassium feldspar supply from India, specify K₂O, iron, colour and the required form. A potash feldspar powder supplier needs the formulation limits and trial acceptance basis.'),
  ('Feldspar Powder and Mesh Sizes','Feldspar powder 200 mesh and feldspar powder 325 mesh are among the published 100–350 mesh options. Agree sieve residue and the selected grade; mesh alone does not describe chemistry.')],
 'Feldspar for Ceramics, Tiles and Glass',
 [('Feldspar for Ceramic Tiles','Compare sodium and potassium contribution, iron, fineness and firing behaviour in the actual ceramic body or glaze. Feldspar for ceramics requires formulation-specific evaluation.'),
  ('Feldspar for Sanitaryware and Glass Manufacturing','Sanitaryware buyers should review firing trials and impurity limits. Feldspar for glass manufacturing needs batch-specific alkali, iron and sizing requirements; the applications do not share one universal grade.')],
 'Feldspar Technical Data Sheets','Feldspar Supply and Export from India',
 [('Can soda and potash feldspar be substituted directly?','No. Sodium and potassium feldspar have different alkali contributions. Your technical team should review chemistry and firing behaviour before a formulation change.'),
  ('What should I send to a feldspar exporter from India?','Specify sodium or potassium grade, lump or powder form, mesh and residue limits, iron, packing, quantity and discharge port. Agree sample and test requirements before ordering.')],
 [('Potassium versus sodium feldspar comparison','/blog/potassium-vs-sodium-feldspar-import-buyer-guide/'),('Quartz sand for ceramics and tiles','/applications/quartz-sand-for-ceramics-and-tiles/'),('Kaolin supplier from India for complementary ceramic raw materials','/products/kaolin--china-clay/')],
 ['Feldspar powder 200 mesh','Feldspar powder 325 mesh','Na2O','K2O','Fe2O3'])

product('kaolin--china-clay','Kaolin & China Clay Supplier and Exporter India','Kaolin & China Clay Supplier from India',
 'Jade Waves is a kaolin and china clay supplier and exporter from India. Review lump and powder forms for ceramics, paints, coatings and paper, with the selected sample’s chemistry, whiteness and processing requirements.',
 [('Kaolin and China Clay Grades','Kaolin powder and lump enquiries are reviewed against the published China Clay reference. The main sample and MIX-82 trial results are separate datasets; do not treat MIX-82 as a universal product specification.'),
  ('Kaolin Technical Specifications','Compare chemical composition, whiteness, L*, loss on ignition, particle size and the intended trial. Specify fineness and sieve residue separately; the published chemistry does not establish a particle distribution.')],
 'Kaolin for Ceramic Tiles, Coatings and Paper',
 [('Kaolin for Ceramic Tiles and Porcelain','Kaolin for ceramics and china clay for ceramic tiles should be evaluated in the proposed body. For kaolin for porcelain, review fired colour, shrinkage and absorption under your firing conditions.'),
  ('Kaolin for Paints and Coatings','Compare whiteness, fineness, dispersion and binder compatibility. Confirm the selected form and trial requirements before approving the filler.'),
  ('Kaolin for Paper Manufacturing','Share brightness, particle distribution and the intended coating or filler use. Availability and suitability require confirmation for the specific process.')],
 'Kaolin Technical Data Sheets','Bulk China Clay Export Supply',
 [('Which kaolin forms can I enquire about?','Published forms are lumps and powder. Air-float, washed and calcined grades are not established by this reference; discuss any treatment requirement before assuming availability.'),
  ('How should a china clay exporter from India confirm a grade?','Identify the sample, chemical and physical test basis, required particle size and application. Agree any additional testing and sample acceptance before commercial supply.')],
 [('Kaolin brightness, fineness and buyer checks','/blog/kaolin-china-clay-brightness-fineness-buyer-guide/'),('Quartz sand for ceramics and tile formulations','/applications/quartz-sand-for-ceramics-and-tiles/'),('Feldspar supplier from India for ceramic formulations','/products/feldspar/')],
 ['Whiteness','Particle size','Loss on ignition','Fe2O3','Al2O3'])

product('talc','Industrial Talc Powder Supplier & Exporter India','Industrial Talc Powder Supplier from India',
 'Jade Waves is an industrial talc powder supplier and exporter from India for plastics, paints, ceramics, rubber and cable compounds. Discuss mesh, whiteness, chemistry and application-specific impurity limits before evaluating a grade.',
 [('Talc Powder Grades and Particle Sizes','For micronized talc powder supply, specify particle distribution, top cut and the test method. Soapstone powder enquiries need mineral identity and composition confirmed; the trade name alone does not establish an equivalent grade.'),
  ('Talc Chemical and Physical Specifications','Request the identified grade’s MgO, SiO₂, whiteness, moisture and applicable impurity results. No numeric grade-wide composition or micron distribution is established by the current product reference.')],
 'Industrial Applications of Talc Powder',
 [('Talc Powder for Plastics and Polymer Compounds','Review particle size, dispersion and polymer formulation requirements in a compounding trial.'),
  ('Talc Powder for Paints and Coatings','Evaluate fineness, whiteness, dispersion and binder compatibility in the proposed coating system.'),
  ('Talc Powder for Ceramics','Compare mineral composition, impurities and firing behaviour in the intended formulation.'),
  ('Talc Powder for Rubber and Cable Compounds','For talc powder for rubber or talc powder for cable compounds, agree loading, processing and relevant impurity requirements with the system manufacturer.')],
 'Talc Powder Technical References','Industrial Talc Export Supply',
 [('Do you offer pharmaceutical or cosmetic talc grades?','This page covers industrial requirements. Regulated-grade availability and compliance are not established by the published reference and require appropriate evidence before any offer.'),
  ('What should I request from an industrial talc powder supplier?','Request identified grade data for particle size, whiteness, MgO, SiO₂ and relevant impurities. Agree any safety or regulatory evidence required for your end use; no asbestos-free certification is asserted here.')],
 [('Talc powder grade selection and RFQ guide','/blog/talc-powder-mesh-brightness-rfq-guide/')],
 ['Particle size','Whiteness','MgO','SiO2','Impurities'])

product('salt','Industrial Salt Supplier & Bulk Salt Exporter India','Industrial Salt Supplier from India',
 'Jade Waves is an industrial salt supplier and exporter from India. Compare non-iodized salt, coarse salt, salt tablets, Salt Brine, PDV Salt, double refined and triple refined salt. Confirm the selected form, technical requirements and sample before ordering.',
 [('Non-Iodized Salt','For non iodized salt supply, specify iodine, NaCl, moisture, insolubles and grain distribution. Non-consumption grades are listed with iodine NIL; confirm the selected reference and test basis.'),
  ('Coarse Salt','Coarse salt is available for enquiries alongside the existing salt grades. Share the required crystal-size distribution, NaCl and impurity limits, moisture, iodine requirement and end use. Coarse describes the grain form; confirm the selected grade and sample rather than assuming it has the same chemistry or iodine level as another salt.'),
  ('Salt Tablets','For salt tablet enquiries, share the application or equipment, tablet dimensions and unit weight, dissolution requirements, purity and packing format. Confirm the proposed tablet specification and evaluation sample before ordering.'),
  ('Salt Brine','For Salt Brine enquiries, specify the intended process, required concentration, chemistry and impurity limits. Confirm whether the requirement is for salt used to prepare brine or for a prepared solution, together with the agreed supply form, handling and delivery format. The photograph is the supplied salt sample reference, not a concentration specification.'),
  ('PDV Salt','Discuss PDV Salt supply from India with the required purity, moisture, grain distribution, iodine requirement and any additive limits. Agree the identified grade, available documents and sample acceptance; the grade name alone does not establish end-use approval.'),
  ('Double Refined Salt','For double refined salt supply, share the required NaCl and impurity limits, moisture, grain size, iodine requirement and packing. Confirm the actual grade analysis and sample rather than inferring specification from the refining description.'),
  ('Triple Refined Salt','For triple refined salt supply, agree chemistry, grain size, iodine and any additive requirements for the intended application. Double and triple refined salt are separate enquiry categories; the shared sample photograph is not evidence that their specifications are identical.'),
  ('Industrial Salt Grades and Specifications','The gallery retains the published salt variants and customizable iodine content. Industrial and food-grade requirements are separate: food or fisheries suitability, regulatory compliance and supporting documents must be verified for the exact grade.')],
 'Salt for Water Treatment and Chemical Processing',
 [('Salt for Water Treatment','Specify NaCl, insolubles, moisture, particle size and dissolving or equipment requirements. Confirm suitability with the water-treatment system operator.'),
  ('Salt for Chemical Industries','Salt for chemical processing requires process-specific impurity limits and brine preparation checks. Share your chemistry specification and analytical methods.'),
  ('De-Icing and Industrial Brine Applications','When evaluating a de-icing salt supplier or industrial brine salt supplier, agree grain size, purity, moisture, handling and destination requirements. Confirm any application standards before approval.')],
 'Industrial Salt Technical References','Industrial Salt Packaging and Export',
 [('What does a bulk industrial salt supplier need for quotation?','Share the end use, selected salt category, supplied form, chemistry, grain size or tablet requirements, iodine requirement, packing, quantity and destination. The agreed grade and acceptance basis govern the offer.'),
  ('Does an iodized gallery reference establish food-grade approval?','No. Iodine customization is a product parameter, not proof of food or fisheries suitability. Food-related enquiries require separate grade, regulatory and document verification.')],
 [('Industrial salt purity and grain-size buyer guide','/blog/industrial-salt-purity-grain-size-buyer-guide/')],
 ['NaCl','Moisture','Iodine','Grain size'])

product('fly-ash','Bulk Fly Ash Supplier & Exporter from India','Fly Ash Supplier from India',
 'Jade Waves is a fly ash supplier and exporter from India for cement, concrete, bricks and blocks. Review dry fly ash and bulk supply against the selected material’s chemical composition, fineness and trial acceptance requirements.',
 [('Dry and Bulk Fly Ash','A dry fly ash supplier should confirm moisture, collection and handling condition, packing and storage requirements. For bulk fly ash supply, agree the transport format and destination unloading arrangements before quotation.'),
  ('Fly Ash Chemical and Physical Specifications','Compare the published chemical composition with fineness, loss on ignition and the required mix trial. Reference values do not establish a classification or standards compliance for every shipment.')],
 'Fly Ash for Cement, Concrete, Bricks and Blocks',
 [('Fly Ash for Cement Manufacturing','Share the cement formulation, chemistry limits, fineness and acceptance tests for technical review.'),
  ('Fly Ash for Concrete','Evaluate the proposed material through your mix design and relevant performance tests. Chemistry alone does not establish concrete performance.'),
  ('Fly Ash for Bricks and Blocks','Review the binder blend, forming and curing process, moisture and trial results before approving bulk use.')],
 'Fly Ash Technical Documentation','Bulk Fly Ash Export Supply',
 [('Do the fly ash specifications establish Class F or Class C?','No classification is asserted from the published reference alone. Request appropriate material identification and supporting documents for any required classification or standard.'),
  ('How should a fly ash exporter from India support a trial?','Agree the identified sample, chemical composition, fineness, loss on ignition and your mix acceptance tests. Confirm packing, shipment terms and documents for the selected supply.')],
 [('Fly ash technical evidence and trial acceptance guide','/blog/fly-ash-technical-documents-trial-acceptance-guide/')],
 ['Fly ash chemical composition','Fly ash specifications','Fineness','Loss on ignition'])

product('copper-slag','Copper Slag Abrasive for Sandblasting | Supplier India','Copper Slag Abrasive Supplier from India',
 'Jade Waves is a copper slag abrasive supplier and exporter from India for sandblasting and industrial surface preparation. Select copper slag blasting media by grit distribution, workpiece and the required surface profile before a trial.',
 [('Copper Slag Abrasive Grit Sizes','The published copper slag grit ranges are 4.00–3.00, 3.00–2.36, 2.36–1.00, 1.00–0.50, 0.50–0.212 mm and 0.212 mm & below. A copper slag grit supplier should confirm retained/passing tolerances for the proposed abrasive.'),
  ('Copper Slag Abrasive Properties','Review the identified grit’s chemistry and required physical properties, including any specified density, hardness or moisture evidence. Copper-bearing chemistry is not evidence of abrasive safety or surface-preparation performance.')],
 'Copper Slag for Sandblasting and Abrasive Blasting',
 [('Copper Slag for Industrial Surface Preparation','Copper slag for abrasive blasting is selected against the substrate, coating and required profile. For copper slag for surface preparation, provide the surface condition, equipment and acceptance criteria.'),
  ('Abrasive Grade Selection and Trial Evaluation','Evaluate copper slag blasting abrasive through a controlled trial, checking profile, cleanliness, dust management and the coating specification. This offer concerns abrasive blasting material; metal recovery and metallurgical feedstock require a different assessment.')],
 'Copper Slag Abrasive Specifications and Technical References','Copper Slag Packaging and Export',
 [('How do I choose copper slag abrasive grit sizes?','Start with the substrate, equipment and coating profile requirements. Agree the sieve distribution and trial acceptance; a nominal size band alone does not prove the required finish.'),
  ('Does a copper slag abrasive exporter from India provide safety certification automatically?','No safety certification, free-silica limit or environmental compliance is asserted here. Agree the applicable evidence and testing for your operation and destination before approval.')],
 [('Copper slag grit sizing and blasting trial guide','/blog/copper-slag-grit-size-blasting-trial-guide/')],
 ['Copper slag abrasive grit sizes','Copper slag abrasive specifications','Chemistry','Moisture'])

product('rubber-granules','SBR Rubber Granules & Crumb Rubber Supplier India','SBR Rubber Granules & Crumb Rubber Supplier from India',
 'Jade Waves is a rubber granules supplier and exporter from India for artificial turf and sports-surface requirements. Compare SBR rubber granules and crumb rubber by material identity, particle size and the intended surface system.',
 [('SBR Rubber Granules and Crumb Rubber','For recycled rubber granules supply, confirm feedstock identity, composition, cleanliness, moisture and grading. As a crumb rubber supplier from India, we review the selected material and its supporting evidence before a system trial.'),
  ('Rubber Granule Sizes and Material Specifications','The colour gallery is a visual reference. Confirm material composition and the exact particle range separately; colour alone does not establish EPDM identity, chemical compliance or performance.')],
 'Rubber Granules for Artificial Turf and Sports Surfaces',
 [('Rubber Granules for Artificial Turf Infill','Artificial turf infill rubber granules must match the turf-system specification for size, composition and installation. Coordinate rubber and silica sand infill selection with the system supplier.'),
  ('Rubber Granules for Sports Fields and Playground Flooring','Review rubber granules for playground flooring through the complete binder and surface system. Any impact, fire, chemical or other safety requirement needs appropriate system evidence; a granule sample alone does not certify the installed surface.')],
 'Rubber Granules Technical Requirements','Rubber Granules Packaging and Export',
 [('Are all displayed colours EPDM granules?','No EPDM availability is asserted. Confirm polymer identity, composition and supporting documents for the selected colour and grade before purchase.'),
  ('What should an SBR rubber granules supplier confirm?','Confirm particle distribution, cleanliness, composition, moisture, quantity and the intended turf or bound-surface system. Agree samples and any system-specific testing before bulk supply.')],
 [('Rubber granules material and surface-system guide','/blog/rubber-granules-material-size-surface-system-guide/'),('Silica sand supplier from India for turf infill review','/products/silica-sand/')],
 ['Particle size','Material composition','Moisture'])

product('pebbles','Decorative & Polished Stone Pebbles Supplier India','Decorative & Polished Stone Pebbles Supplier from India',
 'Jade Waves is a decorative pebbles supplier and exporter from India for landscaping and architectural projects. Compare natural stone pebbles, polished finishes and tumbled stone pebbles using the existing colour and size selections.',
 [('Natural and Polished Decorative Pebbles','As a natural stone and polished pebbles supplier from India, we review colour, finish, nominal size and the project quantity together. Evaluate a physical sample for natural variation.'),
  ('Decorative Pebble Colours, Finishes and Grading','White decorative pebbles and black polished pebbles are visual selections within the gallery. Confirm the selected finish, size tolerance and packing; photographs are not a guarantee of identical natural colour in every batch.')],
 'Pebbles for Landscaping and Architectural Applications',
 [('Pebbles for Architectural Landscaping','When selecting a landscaping pebbles supplier, share the design, indoor or outdoor placement, traffic or exposure and the required finish. Confirm substrate, installation and any project-specific acceptance requirements.')],
 'Decorative Pebble Sample References','Decorative Pebbles Packaging and Export',
 [('How do I order a colour and size?', 'Use the existing selectors to identify the pebble, finish and size, then share the project quantity and destination. Confirm a representative sample and acceptable natural variation before ordering.'),
  ('Can a photograph replace sample approval?','No. Colour, surface texture and grading can vary. Agree the visual reference, sample, packing and acceptance basis with the pebbles exporter before dispatch.')],
 [('Marble chips supplier from India for decorative aggregate','/products/marble-chips/'),('Glass chips supplier from India for surface finishes','/products/glass-chips/')])

product('colour-coated-silica-sand','Colour-Coated Silica Sand Supplier India | Decorative Flooring','Colour-Coated Silica Sand Supplier from India',
 'Jade Waves is a colour-coated silica sand supplier from India for decorative flooring and surface finishes. Compare the six published colours and 0.5–1 mm coated grain before evaluating a sample in your binder system.',
 [('Available Colours and Grain Sizes','Coloured silica sand 0.5–1 mm is the published grain reference. A decorative coloured sand supplier should confirm the selected colour, distribution and coating requirements for the application.'),
  ('Coating Compatibility and Sample Evaluation','For coloured silica sand export, evaluate colour, dispersion and coating compatibility with the proposed binder. Industrial silica chemistry does not prove coating durability or resin compatibility.')],
 'Coloured Silica Sand for Epoxy Flooring and Terrazzo',
 [('Coloured Silica Sand for Epoxy Flooring','Share the resin, application method, texture and finish requirements. Approve an identified sample through your flooring-system trial.'),
  ('Decorative Sand for Terrazzo and Surface Finishes','Coloured sand for terrazzo needs a defined grain blend, binder and visual reference. If your specification calls for coloured quartz sand or decorative quartz aggregate, confirm the substrate identity before treating it as equivalent.')],
 'Decorative Sand Sample and Technical References','Colour-Coated Sand Packaging and Export',
 [('Is this automatically quartz sand for decorative flooring?','The published offer is colour-coated silica sand. Quartz terminology and equivalence require substrate identity confirmation; no additional quartz-grade or coating performance claim is made.'),
  ('What should I confirm with a coloured silica sand exporter?','Agree colour, 0.5–1 mm grading, coating and binder compatibility, sample approval, quantity, packing and destination. Confirm any additional performance testing separately.')],
 [('Grouting sand supplier from India for filler formulations','/products/grout-sand/'),('Glass chips for terrazzo and decorative concrete','/products/glass-chips/'),('Marble chips for terrazzo blends','/products/marble-chips/')],
 ['Coloured silica sand 0.5–1 mm'])

product('glass-chips','Glass Chips & Terrazzo Glass Aggregate Supplier India','Glass Chips & Terrazzo Aggregate Supplier from India',
 'Jade Waves is a glass chips supplier and exporter from India for terrazzo, epoxy flooring and decorative concrete. Compare coloured glass chips and crushed glass aggregate by finish, chip size and binder compatibility.',
 [('Decorative Glass Chips and Aggregate','As a decorative glass chips supplier, we retain the six published finishes and 1–3, 3–6 and 6–9 mm grades. Agree a chip distribution and approved visual sample for the selected finish.')],
 'Glass Chips for Terrazzo and Decorative Surfaces',
 [('Glass Chips for Terrazzo','A terrazzo glass chips supplier needs the cement or resin binder, chip blend, casting method and polishing requirements. Trial the selected aggregate for appearance and compatibility before bulk use.'),
  ('Glass Aggregate for Epoxy Flooring','Review chip size, colour, resin wetting and dispersion in the intended epoxy system. A display photograph does not establish bond or floor-system performance.'),
  ('Glass Chips for Decorative Concrete','Evaluate the proposed glass and cement system, including any required compatibility or durability tests. Agree the trial and acceptance basis with the project technical team.')],
 'Glass Chip Size and Sample References','Bulk Glass Chips Supply',
 [('How do I compare coloured glass chips?','Use the gallery to select finish and chip size, then approve a representative sample under your binder and lighting conditions. Confirm quantity, packing and natural batch variation.'),
  ('Can I request a trial before bulk glass chips export?','Yes, discuss the application, required finish and grading, sample quantity and destination. Availability, delivery arrangements and any testing are agreed for the enquiry.')],
 [('Marble chips supplier from India for terrazzo aggregate','/products/marble-chips/'),('Colour-coated silica sand for decorative flooring','/products/colour-coated-silica-sand/'),('Grout filler sand for tile-joint formulations','/products/grout-sand/')],
 ['1–3 mm','3–6 mm','6–9 mm'])

product('grout-sand','Grout Filler Sand Supplier & Exporter India','Grouting Sand & Grout Filler Supplier from India',
 'Jade Waves is a grouting sand supplier and grout sand exporter from India for industrial filler formulations. Compare coloured filler sand by mesh, colour and binder compatibility before using it in tile-joint products.',
 [('Coloured Grout Filler Sand','This is a raw filler material for manufacturers, not a complete ready-to-use grout. The formulated binder, additives and installation requirements remain the responsibility of the grout-system producer.'),
  ('Mesh Sizes and Colour Options','Grout filler sand 100 mesh and grout filler sand 150 mesh are listed alongside a 0.5–1 mm grain option. Agree the exact grade, sieve method, residue and colour; these sizes are separate selections.')],
 'Grout Sand for Tile Joint Formulations',
 [('Sand for Grout Manufacturing','Review silica sand for tile grout against the binder, rheology, particle distribution and finish requirements. Sand for tile joint fillers needs evaluation in the complete formulation.'),
  ('Binder Compatibility and Sample Evaluation','A grout filler sand supplier should identify the sample colour and grade. Trial dispersion, finish and the manufacturer’s required formulation tests before approving bulk use.')],
 'Grout Filler Sample and Grade References','Grouting Sand Packaging and Export',
 [('Can I apply this directly as tile grout?','No. It is raw filler sand for grout manufacturing and related formulations. It requires the appropriate binder and additives; it is not a packaged ready-to-use grout.'),
  ('How should I specify the fine mesh grades?','State 100 mesh or 150 mesh, the sieve standard and allowed residue, plus colour, binder system and quantity. Agree the sample and acceptance tests before export supply.')],
 [('Colour-coated silica sand supplier from India','/products/colour-coated-silica-sand/'),('Glass chips for decorative surface formulations','/products/glass-chips/')],
 ['Grout filler sand 100 mesh','Grout filler sand 150 mesh'])

product('marble-chips','Marble Chips & Terrazzo Aggregate Supplier India','Marble Chips & Terrazzo Aggregate Supplier from India',
 'Jade Waves is a marble chips supplier and exporter from India for terrazzo and decorative flooring. Compare coloured marble chips, chip sizes and blends for cement, epoxy and precast applications.',
 [('Decorative Marble Chips and Aggregate','As a decorative marble chips and marble aggregate supplier from India, we review the colour, size blend and visual reference together. The gallery retains twelve colour selections and five published chip ranges.')],
 'Marble Chips for Terrazzo and Decorative Flooring',
 [('Marble Chips for Terrazzo','Terrazzo marble aggregate should match the casting thickness, binder, blend and polishing requirements. Approve a representative trial for the intended finish.'),
  ('Marble Chips for Cement and Epoxy Flooring','Evaluate marble chips for decorative flooring in the selected binder system. Confirm chip grading, natural colour variation and surface requirements before bulk use.'),
  ('Marble Aggregate for Precast Terrazzo','Marble chips for precast terrazzo require a defined blend, moulding and curing process, and finishing trial. Agree the producer’s acceptance criteria for the identified aggregate.')],
 'Marble Chip Size and Sample References','Bulk Marble Chips Export Supply',
 [('Which marble chip sizes are listed?','The published ranges are 0.5–1.5, 1–3, 3–6, 6–9 and 9–12 mm. Confirm the selected colour, size distribution, blend and sample before placing an order.'),
  ('What should I share for a bulk marble chips enquiry?','Share the terrazzo or flooring application, binder, colour, chip size, quantity and destination. Agree packing and acceptable natural variation with the marble chips exporter.')],
 [('Glass chips supplier from India for terrazzo blends','/products/glass-chips/'),('Decorative pebbles supplier from India for landscaping','/products/pebbles/'),('Colour-coated silica sand for decorative surfaces','/products/colour-coated-silica-sand/')],
 ['0.5–1.5 mm','1–3 mm','3–6 mm','6–9 mm','9–12 mm'])

# A separate reference prevents old snapshot values appearing as universal specs.
REFERENCE_NOTE = 'Published values describe the identified reference or sample. They are not universal grade limits or guaranteed shipment specifications. Agree the selected grade, test method, acceptance limits and current evidence before ordering.'

TABLES = {
 'bentonite': ('Bentonite Grades and Technical Specifications — drilling and piling reference',
  ['Parameter','Drilling / piling TDS'], [
   ['Moisture','14% max'],['pH at 2% suspension','9–11'],['200 BSS mesh passing','85% min'],
   ['Liquid limit','450% min'],['Slurry density','1.0–1.20 g/cc'],['Gel index','60 mL min'],
   ['Marsh funnel viscosity','50 seconds min'],['Filtrate loss','18 mL max'],['Filter cake after 24-hour maturation','1–2 mm']],
  [('Drilling and piling bentonite technical data sheet','/assets/tds/bentonite-technical-data-sheet.pdf')]),
 'silica-flour': ('Silica Flour Chemical and Physical Specifications',
  ['Parameter','Grade A reference','Grade B reference'],[
   ['SiO₂','99.04%','98.87%'],['Fe₂O₃','0.02%','0.02%'],['Whiteness','91.82','88.23'],['L*','96.85','95.13'],
   ['Chemical analysis LOI','0.36%','0.25%'],['Physical properties LOI','0.47%','Not reported in this comparison']],
  [('Silica Flour Grade A parameter sheet','/assets/grade-sheets/silica-flour-grade-a-parameter-sheet.pdf'),('Silica Flour Grade B parameter sheet','/assets/grade-sheets/silica-flour-grade-b-parameter-sheet.pdf')]),
 'quartz-sand-for-ceramics': ('Quartz Chemical and Physical Specifications',
  ['Parameter','Grits Q1','Grits Q2','Powder reference'],[
   ['SiO₂','>99.0%','>99.0%','>99.0%'],['Fe₂O₃','0.06% max','0.06% max','0.06% max'],
   ['Colour L','91 min','90 min','Q1: 91 min / Q2: 89 min'],['Humidity','0.3% max','0.3% max','0.3% max'],
   ['Sizing','In range >90%; upper <5%; lower <5%','In range >90%; upper <5%; lower <5%','Residue <1%; 200 / 325 / 400 mesh BSS'],
   ['LOI, as printed','0.1 max','0.1 max','0.1 max']],
  [('Quartz Grits Q1 parameter sheet','/assets/grade-sheets/quartz-grits-q1-parameter-sheet.pdf'),('Quartz Grits Q2 parameter sheet','/assets/grade-sheets/quartz-grits-q2-parameter-sheet.pdf'),('Quartz Powder parameter sheet','/assets/grade-sheets/quartz-powder-c-parameter-sheet.pdf')]),
 'kaolin--china-clay': ('China Clay Main Sample — Chemical and Physical Reference',
  ['Parameter','Main China Clay sample'],[
   ['SiO₂','47.43%'],['Al₂O₃','37.01%'],['Fe₂O₃','0.29%'],['Whiteness','86.17'],['L*','94.48'],
   ['Chemical analysis LOI','13.21%'],['Physical properties LOI','13.15%'],['Water absorption','22.81%'],['Residue at 240#, after 2 min grinding','0.13%'],['MIX-82 trial — whiteness / L*','67.54 / 85.78'],['MIX-82 trial — shrinkage','11.34%']],
  [('China Clay parameter sheet, including separate MIX-82 results','/assets/grade-sheets/china-clay-parameter-sheet.pdf')]),
}

SPEC_HEADINGS = {
 'silica-sand':'Silica Sand Grades & Specifications', 'silica-flour':'Silica Flour Grade Reference',
 'quartz-sand-for-ceramics':'Quartz Sand, Grits and Powder Specifications',
 'bentonite':'Bentonite Drilling and Piling Reference', 'kaolin--china-clay':'Kaolin Technical Specifications',
 'feldspar':'Sodium and Potassium Feldspar Specifications', 'talc':'Talc Grade and Particle-Size Requirements',
 'salt':'Industrial Salt Grade Reference', 'fly-ash':'Fly Ash Chemical and Physical Specifications',
 'copper-slag':'Copper Slag Abrasive Properties', 'rubber-granules':'Rubber Granule Material and Grading Requirements',
}


def apply_product_data(products):
    for p in products:
        c = PRODUCTS[p['slug']]
        p.update(seo_title=c['title'], seo_h1=c['h1'], short_copy=c['intro'],
            meta_description=description(p['slug']), seo=c)
        p['applications'] = [title for title,_ in c['applications']]
        p['specification_copy'] = REFERENCE_NOTE
        if p['slug']=='bentonite':
            p['summary_spec']='Drilling / piling reference · pH 9–11'
            p['commercial_fit']='Agree application-specific tests; drilling values do not qualify foundry or absorbent grades.'
        if p['slug']=='salt':
            p['forms'] = [entry['name'] for entry in salt_gallery.catalogue()]
            p['specs']=['Selected industrial reference NaCl: 99.00% min','Published whiteness reference: 92','Iodine NIL for non-consumption grades','Iodine reference: 25-30 PPM for edible grades; food-grade approval requires separate verification', 'Other salt grades: Confirm grade-specific chemistry and end-use requirements']
            p['commercial_fit']='Industrial grade, grain size and end-use requirements are agreed separately from food-grade approval.'
        if p['slug']=='rubber-granules':
            p['commercial_fit']='Confirm the selected composition and complete surface-system requirements before approval.'
        if p['slug']=='fly-ash':
            p['specs'] += ['Reference LOI: below 1%','Reference fineness, residue on 45 µm sieve: below 12%']
        if p['slug']=='talc':
            p['specs']=['Particle size: Confirm grade-specific distribution','Whiteness: Request identified grade result','MgO and SiO₂: Request selected grade analysis','Impurities: Agree application-specific evidence']
            p['summary_spec']='Industrial grades · particle size and evidence to be agreed'


def description(slug):
    # Product-specific, factual summaries; no search-volume or performance claims.
    return {
     'bentonite':'Sodium and calcium bentonite from India. Review drilling and piling reference values, foundry and absorbent requirements, samples and bulk export supply.',
     'silica-sand':'Silica sand supplier and exporter from India for glass, filtration, foundry and turf. Review chemistry, grain sizes, technical references and bulk packing.',
     'quartz-sand-for-ceramics':'Quartz sand, grits and powder from India. Compare Q1/Q2 references, 200/325/400 mesh powder, glass and engineered-stone requirements before enquiry.',
     'silica-flour':'Silica flour and ground silica powder from India. Compare Grade A/B chemistry, whiteness and 80/300/500 mesh options for ceramics, paints and coatings.',
     'feldspar':'Sodium and potassium feldspar from India in lumps and powder. Review soda and potash grades, 200/325 mesh options, ceramic trials and export requirements.',
     'kaolin--china-clay':'Kaolin and china clay from India in lump and powder forms. Review chemistry, whiteness, LOI and sample requirements for ceramics, coatings and paper.',
     'talc':'Industrial talc powder from India for plastics, paints, ceramics, rubber and cable compounds. Discuss particle size, whiteness and grade-specific evidence.',
     'salt':'Industrial salt from India: tablets, brine, PDV, coarse, non-iodized, double and triple refined grades. Iodine content is customizable to client requirements.',
     'fly-ash':'Dry and bulk fly ash from India for cement, concrete, bricks and blocks. Review chemical composition, fineness, LOI and trial acceptance requirements.',
     'copper-slag':'Copper slag abrasive from India for sandblasting and surface preparation. Compare grit sizes, material references and trial requirements before bulk supply.',
     'rubber-granules':'SBR rubber granules and crumb rubber from India. Review composition, grading, colours and trial requirements for artificial turf and sports surface systems.',
     'pebbles':'Decorative stone pebbles from India. Compare natural, polished and tumbled finishes, colours, size selections and samples for architectural landscaping.',
     'colour-coated-silica-sand':'Colour-coated silica sand from India in six colours and 0.5–1 mm grain. Evaluate samples for epoxy flooring, terrazzo and decorative surface formulations.',
     'glass-chips':'Glass chips and terrazzo glass aggregate from India. Compare six finishes and 1–3, 3–6 and 6–9 mm grades for terrazzo, epoxy flooring and decorative concrete. Request a sample.',
     'grout-sand':'Grout filler sand from India in 25 shades, including 100 and 150 mesh grades. Review a sample for industrial tile-joint and grout formulations.',
     'marble-chips':'Marble chips and terrazzo aggregate from India. Compare twelve colours and five chip sizes for cement, epoxy flooring and precast terrazzo. Request a sample.',
    }[slug]


def blocks(items):
    return ''.join(f'<article class="ml-reading-section" data-reveal><h3>{e(title)}</h3><p>{e(copy)}</p></article>' for title,copy in items)


def grade_content(slug):
    c=PRODUCTS[slug]
    content=f'<section class="ml-section" id="grade-selection"><div class="ml-container ml-reading"><h2>{e(c["grades"][0][0])}</h2><p>{e(c["grades"][0][1])}</p>{blocks(c["grades"][1:])}</div></section>'
    if slug in TABLES:
        title,columns,rows,links=TABLES[slug]
        content+=f'<section class="ml-section"><div class="ml-container"><h2>{e(title)}</h2><p>{e(REFERENCE_NOTE)}</p><div class="ml-table-wrap" tabindex="0" role="region" aria-label="{e(title)}"><table class="ml-spec-table sitewide-grade-table sitewide-grade-table--{len(columns)}"><caption>{e(title)}</caption><thead><tr>'+''.join(f'<th scope="col">{e(x)}</th>' for x in columns)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<{tag}'+(' scope="row"' if i==0 else '')+f'>{e(x)}</{tag}>' for i,x in enumerate(row) for tag in ['th' if i==0 else 'td'])+'</tr>' for row in rows)+'</tbody></table></div><p>'+ ' · '.join(f'<a href="{href}">{e(label)}</a>' for label,href in links)+'</p></div></section>'
    return content


def application_content(slug):
    c=PRODUCTS[slug]
    return f'<section class="ml-section ml-section--applications"><div class="ml-container ml-reading"><h2>{e(c["applications_title"])}</h2>{blocks(c["applications"])}</div></section>'


def supply_content(slug,packing='Packing confirmed for the selected product'):
    c=PRODUCTS[slug]
    return f'''<section class="ml-section" id="export-supply"><div class="ml-container ml-reading"><h2>{e(c['supply'])}</h2>
      <p>Discuss {e(c['h1'].split(' Supplier')[0].lower())} supply from India with the end use, selected grade, quantity and destination in one brief. {e(packing)}. Agree the bag or loading format, shipment basis, document set and delivery window before ordering.</p>
      <h3>Sample and shipment acceptance</h3><p>Review the identified material reference and agree sample approval and shipment acceptance limits. Confirm availability of batch-wise COAs, independent testing, retained samples, pre-shipment or loading inspections where required; these arrangements and any costs are subject to agreement.</p>
      <p>Enquiries are welcome from Vietnam, the Philippines, Maldives, Mauritius and other international markets. Availability and destination requirements are confirmed for the order.</p>
      <a class="ml-text-link" href="#contact" data-set-request="TDS">Share Your Technical Requirements ↗</a>
      <a class="ml-text-link" href="#contact" data-set-request="Sample">Request Sample Evaluation ↗</a>
      <h3>Related technical resources</h3><p>{' · '.join(f'<a href="{href}">{e(label)}</a>' for label,href in c['links'])}</p></div></section>'''


def faq(slug):
    c=PRODUCTS[slug]
    markup=''.join(f'<details class="ml-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in c['faqs'])
    schema=[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in c['faqs']]
    return markup,schema


def special_content(slug,packing):
    c=PRODUCTS[slug]
    markup=grade_content(slug)+application_content(slug)+supply_content(slug,packing)
    markup+=f'<section class="ml-section"><div class="ml-container"><h2>{e(c["h1"].split(" Supplier")[0])} Purchasing FAQs</h2><div class="ml-faq-list">{faq(slug)[0]}</div></div></section>'
    return markup

TABLES['silica-sand'] = ('Silica Sand Published Sample Reference', ['Parameter','Reference result'],[
 ['SiO₂','98.07%'],['Fe₂O₃','0.30%'],['Moisture','<0.10%'],['AFS','42'],['Loss on ignition','0.29%'],
 ['Grain-size basis','See sieve-by-sieve analysis in the identified parameter sheet']],
 [('Silica Sand parameter sheet and sieve analysis','/assets/grade-sheets/silica-sand-parameter-sheet.pdf')])
TABLES['feldspar'] = ('Soda and Potash Feldspar Grade Comparison', ['Parameter','S1','S2','P1','P2','P White'],[
 ['Na₂O','10% (±1%)','8% (±1%)','2.5% (±0.5%)','3% (±1%)','3%'],
 ['K₂O','0.50% (±0.5%)','2% (±1%)','12% (±1%)','10% (±1%)','10%'],
 ['LOI','0.10%','0.20%','0.10%','0.20%','0.25%']],
 [('Soda/Sodium Feldspar parameter sheet','/assets/grade-sheets/soda-feldspar-parameter-sheet.pdf'),('Potash/Potassium Feldspar parameter sheet','/assets/grade-sheets/potash-feldspar-parameter-sheet.pdf')])


def hdpe_content():
    return '''<section class="ml-section"><div class="ml-container ml-reading"><h2>HDPE Pipes, Fittings and Connection Methods</h2>
      <p>As an HDPE pipe fittings supplier and industrial plastic piping supplier from India, Jade Waves reviews the pipe, fitting and joint as one system. Browse pipes, butt-fusion fittings and electrofusion fittings through the existing range links; valves, accessories and equipment remain available in the catalogue filters.</p>
      <h3>Material grades, SDR and pressure rating</h3><p>Specify the material grade, outside diameter, wall thickness or SDR, operating pressure and temperature, conveyed fluid and required approvals. Confirm each value for the selected item; a catalogue size is not a project compliance statement.</p>
      <h3>HDPE Pipes for Water Supply and Irrigation</h3><p>For HDPE pipes for water supply or HDPE pipes for irrigation, share the service, installation conditions and jointing method. Agree the selected pipe and fitting compatibility and any application-specific approval requirements before ordering.</p>
      <h3>HDPE Piping for Industrial Applications</h3><p>Identify the medium, temperature, pressure and installation environment. Confirm chemical compatibility and the jointing procedure for the particular pipe, fitting and equipment.</p>
      <h2>HDPE Pipes and Fittings Export from India</h2><p>When evaluating an HDPE pipes exporter or HDPE fittings exporter from India, retain the item reference, dimensions, connection method and required evidence in the enquiry. Agree availability, quantity, packing, document set, discharge port and shipment terms.</p>
      <p>Use the product cards and filters to compare catalogue entries. Item links preserve your selected product within the main catalogue; the dedicated <a href="/products/hdpe-pipes/">HDPE pipes supplier from India</a>, <a href="/products/hdpe-butt-fusion-fittings/">HDPE butt-fusion fitting range</a> and <a href="/products/hdpe-electrofusion-fittings/">HDPE electrofusion fitting range</a> provide focused size tables.</p>
    </div></section>'''
