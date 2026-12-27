import re,sys
sec={};cur=None
for l in open('/usr/share/PrusaSlicer/profiles/PrusaResearch.ini',encoding='utf8'):
    l=l.rstrip('\n')
    if re.match(r'^\[.+\]\s*$',l): cur=sec.setdefault(l.strip()[1:-1],{});continue
    if l.lstrip().startswith('#') or '=' not in l or cur is None: continue
    k,v=l.split('=',1);cur[k.strip()]=v.strip()
def res(t,n):
    s=sec[f'{t}:{n}'];o={}
    for p in [x.strip() for x in s.get('inherits','').split(';') if x.strip()]:o.update(res(t,p))
    o.update({k:v for k,v in s.items() if k!='inherits'});return o
c={}
for t,n in(('printer','Original Prusa MK3.5 0.4 nozzle'),('filament','Generic PLA @MK3.5'),('print','0.20mm STRUCTURAL @MK3.5 0.4')):
    r=res(t,n)
    c.update({k:v for k,v in r.items() if k not in('renamed_from','alias')})
    c[{'print':'print_settings_id','filament':'filament_settings_id','printer':'printer_settings_id'}[t]]=n
for k in('compatible_printers_condition','compatible_prints_condition'):c.pop(k,None)
c.update(fill_density='20%',perimeters='3',brim_type='no_brim',skirts='0',support_material='0')
open('mk35.ini','w').write(''.join(f'{k} = {v}\n' for k,v in c.items()))
for k in('layer_height','first_layer_height','nozzle_diameter','temperature','first_layer_temperature','bed_temperature','printer_model','bed_shape','elefant_foot_compensation','perimeters','binary_gcode','gcode_flavor','perimeter_speed','external_perimeter_speed'):print(k,c.get(k))
print(c['start_gcode'][:900])
