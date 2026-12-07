"""Catalogue transcription. Pages are one-based; visual slots are zero-based.

Slots follow the rendered page, row by row (not the PDF resource-name order).

Only item identities and legible sizes are transcribed. Conflicting temperature,
PN/SDR tables, material labels and certifications are not silently corrected.
"""
GROUPS = ['Pipes', 'Industrial valves', 'Butt fusion fittings', 'Socket fusion fittings',
          'Spigot fittings', 'Compression fittings', 'Electrofusion fittings',
          'Fabricated fittings', 'Accessories', 'Joining equipment']
ITEMS = []

def add(page, start, group, material, rows):
    for offset, row in enumerate(rows):
        name, size = row if isinstance(row, tuple) else (row, 'Confirm for the selected item')
        ITEMS.append(dict(id=f'p{page:02d}-{start+offset:02d}', page=page, image=start+offset,
                          group=group, material=material, name=name, size=size))

for index, (material, size) in enumerate([
    ('HDPE','16–630 mm; availability depends on grade and SDR'), ('MDPE','15–315 mm'),
    ('PP-R','15–400 mm'), ('PP-H','15–450 mm'), ('PVDF','15–160 mm'),
    ('PE-RT','20–160 mm'), ('PP','20–400 mm')]):
    add(4,index,'Pipes',material,[(material+' pipe',size)])

valves = [
    ('3-piece ball valve · flanged','½–12 in'), ('3-piece ball valve · screwed','½–4 in'),
    ('2-piece ball valve · flanged','1–4 in'), ('Diaphragm valve · flanged','½–4 in'),
    ('Diaphragm valve · screwed','½–1 in'), ('Foot valve · flanged','1½–12 in'),
    ('Foot valve · screwed','1–4 in'), ('Non-return valve · flanged','1½–12 in'),
    ('Non-return valve · screwed','1–4 in'), ('Flow indicator · flanged','1–12 in'),
    ('Full-view flow indicator','1–6 in'), ('Butterfly valve','2–10 in'),
    ('Y-type strainer · flanged','1–4 in'), ('Y-type strainer · screwed','½–2 in'),
    ('Double-window sight glass','1–2 in')]
add(5,0,'Industrial valves','PP / ISO-PP',valves)
add(5,15,'Industrial valves','HDPE',[valves[0]])
add(5,16,'Industrial valves','PP-H',[valves[0],valves[2],('True-union ball valve · socket','½–4 in'),valves[3],valves[4]])
add(6,0,'Industrial valves','PP-H',valves[5:])
pvdf_valves = [valves[0],valves[1],valves[2],('True-union ball valve · socket','½–4 in'),
               ('Diaphragm valve · flanged — material label to confirm','½–4 in'),valves[4],*valves[5:14]]
add(6,10,'Industrial valves','PVDF',pvdf_valves)
ITEMS[-11]['material'] = 'Material to confirm'  # PVDF section labels this item ISO-PP.
add(7,0,'Industrial valves','PVDF',[valves[14]])
add(7,1,'Industrial valves','Material to confirm',[
    ('3-piece ball valve · flanged — PP / PP-R label to confirm','½–12 in')])

butt = [('Long-neck stub end','½–24 in'),('Extra-long tail piece','1–12 in'),
        ('Extra-long tail piece with joint flange','1–8 in'),('Short-neck stub end','½–12 in'),
        ('Slip-on flange','½–20 in'),('Blind flange','½–20 in'),
        ('Threaded / pipe-bore flange','½–20 in'),('M.S. steel insert flange','½–20 in'),
        ('End cap','½–24 in'),('Moulded 90° elbow','½–24 in'),
        ('Moulded tee','½–24 in'),('Reducer','1 × ½–12 × 10 in')]
add(7,2,'Butt fusion fittings','PP',butt)
hdpe_butt = list(butt); hdpe_butt[1] = ('Extra-long tail piece','½–24 in')
add(8,0,'Butt fusion fittings','HDPE',hdpe_butt)
pph_butt = list(butt); pph_butt[1] = ('Extra-long tail piece','½–12 in')
add(8,12,'Butt fusion fittings','PP-H',pph_butt[:10])
add(9,0,'Butt fusion fittings','PP-H',pph_butt[10:])
pvdf_butt = list(butt); pvdf_butt[2] = ('Extra-long tail piece with joint flange','½–4 in')
add(9,2,'Butt fusion fittings','PVDF',pvdf_butt)

socket = [('Socket','20–160 mm'),('90° elbow','20–160 mm'),('45° elbow','20–160 mm'),
          ('Equal tee','20–160 mm'),('Unequal tee','20–160 mm'),('End cap','20–160 mm'),
          ('Reducer','25 × 20–160 × 110 mm'),('Union','20–160 mm'),
          ('Female threaded adaptor · brass / SS','20–160 mm'),
          ('Male threaded adaptor · brass / SS','20–160 mm'),
          ('Female threaded 90° elbow · brass / SS','20–160 mm'),
          ('Male threaded 90° elbow · brass / SS','20–160 mm'),
          ('Female threaded tee · brass / SS','20–160 mm'),
          ('Male threaded tee · brass / SS','20–160 mm'),('Flange adaptor','20–160 mm')]
add(9,14,'Socket fusion fittings','PP-H',socket[:5])
pph_socket = list(socket[5:]); pph_socket[8] = ('Male threaded fitting — catalogue label to confirm','20–160 mm')
add(10,0,'Socket fusion fittings','PP-H',pph_socket)
ppr_butt = list(butt[:9]); ppr_butt[5] = ('Blind flange','½–24 in')
add(10,10,'Butt fusion fittings','PP-R',ppr_butt)
add(10,19,'Socket fusion fittings','PP-R',socket[:5])
add(11,0,'Socket fusion fittings','PP-R',socket[5:])

add(11,10,'Spigot fittings','HDPE',[
    ('90° spigot elbow','63–400 mm'),('45° spigot elbow','63–315 mm'),
    ('Spigot equal tee','63–400 mm'),('Spigot unequal tee','63–400 mm'),
    ('Spigot reducer','63–400 mm'),('Spigot end cap','75–315 mm'),
    ('Spigot four-way cross','63–315 mm'),('Spigot Y-tee','63–315 mm')])
compression = [('Coupler','20–110 mm'),('Plain 90° elbow','20–110 mm'),('End cap','20–110 mm'),
               ('Equal tee','20–110 mm'),('Male threaded 90° elbow','20–110 mm'),
               ('Female threaded 90° elbow','20–110 mm'),('Male threaded adaptor','20–110 mm'),
               ('Female threaded adaptor','20–110 mm'),('Female threaded adaptor · brass / SS','20–110 mm'),
               ('Male threaded adaptor · brass / SS','20–110 mm'),('Female threaded elbow · brass / SS','20–110 mm'),
               ('Male threaded elbow · brass / SS','20–110 mm'),('Male threaded reducing tee','20–110 mm')]
add(11,18,'Compression fittings','PE pipe connections',compression[:5])
add(12,0,'Compression fittings','PE pipe connections',compression[5:])
add(12,8,'Electrofusion fittings','HDPE',[
    ('Coupler','20–630 mm'),('90° elbow','20–400 mm'),('45° elbow','20–400 mm'),
    ('Equal tee','20–400 mm'),('Fabricated Y-tee','20–630 mm'),('Reducer','32–315 mm'),
    ('Saddle','63–315 mm'),('Tapping tee','63–315 mm')])
add(12,16,'Electrofusion fittings','PP-H',[
    ('Coupler','20–630 mm'),('90° elbow','20–400 mm'),('45° elbow','20–400 mm'),
    ('Equal tee','20–630 mm'),('Unequal tee','25–315 mm')])
add(13,0,'Electrofusion fittings','PP-H',[('Reducer','32–315 mm'),('End cap','32–315 mm')])
add(13,2,'Electrofusion fittings','PP-R',[
    ('Coupler','Size to confirm'),('90° elbow','Size to confirm'),('45° elbow','Size to confirm'),
    ('Equal tee','Size to confirm'),('Unequal tee','25–315 mm'),('Reducer','32–315 mm'),('End cap','20–315 mm')])
for start, material in [(9,'HDPE'),(14,'PVDF')]:
    add(13,start,'Fabricated fittings',material,[(name,'63–1200 mm') for name in
        ['Fabricated 90° elbow','Fabricated 45° elbow','Fabricated tee','Fabricated four-way cross','Fabricated Y-tee']])

accessories = [('PP hose nipple · flanged','32 × 25–110 × 110 mm'),('PP blue mechanical saddle','32–315 mm'),
    ('PP black mechanical saddle','32–315 mm'),('DI saddle','32–315 mm'),('Integrated saddle','32–315 mm'),
    ('Pall rings','1–3 in'),'Scoop', 'Filter-press cock · red','Filter-press cock · blue','Scraper',
    'Spade',('Chemical dryer tray','16 × 32 × 1¼ in'),'Shovel with handle','Electroplating filter plate',
    'Sampler','Impeller','PP / PP-H / PVDF / glass-filled nuts and bolts','Threaded pipe nipple',
    'Cooling-tower nozzles',('Level indicator','½, ¾ and 1 in')]
add(14,0,'Accessories','Item-specific',accessories)
add(14,20,'Joining equipment','Item-specific',[
    'Socket fusion welding machine','Electrofusion welding machine','Butt fusion welding machine',
    'Pipe scraper','Pipe peeling tool'])

# Material ambiguity stays visible instead of being promoted to a compatibility claim.
APPLICATIONS = {
    'HDPE':['Water supply','Sewage','Irrigation','Gas distribution','Mining and industrial fluid transport'],
    'MDPE':['Gas distribution','Water service connections','Irrigation','Underground utility networks'],
    'PP-R':['Hot and cold water','HVAC','Plumbing','Industrial applications'],
    'PP-H':['Chemical processing','Water treatment','Industrial drainage','Laboratory and process systems'],
    'PVDF':['Chemical processing','Pharmaceutical processes','Semiconductors','High-purity water systems'],
    'PE-RT':['Underfloor and radiant heating','Hot and cold water','Industrial piping'],
    'PP':['Chemical processing','Water treatment','Industrial fluid handling','Pharmaceutical and process piping'],
}

for item in ITEMS:
    item['note'] = ('Catalogue image-to-item pairing needs confirmation.'
                    if item['id'] in {'p08-08','p08-09','p08-11'} else '')
