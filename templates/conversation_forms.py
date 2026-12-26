"""Compact conversations, with optional procurement detail on existing endpoints."""
from html import escape, unescape
import re,json

def simplify(body,path,g=None):
 vi=path.startswith('/vi/')
 labels=dict(name='Họ tên' if vi else 'Full name',company='Tên công ty' if vi else 'Company name',email='Địa chỉ email' if vi else 'Email address',notes='Chúng tôi có thể hỗ trợ gì?' if vi else 'How can we help you?')
 def form(match):
  markup=match[0]
  if 'data-inquiry-form' not in markup:return markup
  opening=markup[:markup.index('>')+1]
  fields=re.findall(r'<label\b[^>]*>.*?</label>',markup,re.S)
  basic={};detail=[];hidden=[];context={}
  for field in fields:
   m=re.search(r'name="([^"]+)"',field);name=m[1] if m else ''
   if 'data-qualification-timing' in field:continue
   if 'data-qualification-technical' in field:
    field=field.replace('data-qualification-technical','name="notes"');name='notes'
   if name in {'name','company','email','notes'} or 'data-decorative-message' in field:
    key=name if name in labels else 'notes'
    control=re.search(r'<(?:input|textarea)\b.*',field,re.S)[0].rsplit('</label>',1)[0]
    if key=='notes':control=re.sub(r'placeholder="[^"]*"','placeholder=""',control)
    basic[key]=f'<label'+(' class="form-grid__wide"' if key=='notes' else '')+'><span>'+labels[key]+(' *' if key in {'name','email'} else ' <small>(optional)</small>' if not vi else '')+'</span>'+control+'</label>'
   elif name in {'product','application'}:
    value=re.search(r'\bvalue="([^"]*)"',field)
    if value and value[1]:
     context[name]=unescape(value[1]);hidden.append(f'<input type="hidden" name="{name}" value="{escape(context[name])}">')
    elif name:detail.append(field)
   elif name!='phone':detail.append(field)
  # Existing decorative notes retain their selection synchronization hooks.
  for node in re.findall(r'<input\b[^>]*type="hidden"[^>]*>',markup):
   name=re.search(r'name="([^"]+)"',node)
   if not name:continue
   if name[1] in {'product','application'} and name[1] not in context:
    value=re.search(r'value="([^"]*)"',node)
    if value and value[1]:context[name[1]]=unescape(value[1])
   if name[1]=='notes' and 'data-supplier-qualification' in markup:continue
   if name[1] in {'product','application'} and any('name="'+name[1]+'"' in x for x in hidden):continue
   hidden.append(node)
  if 'notes' not in basic:basic['notes']=f'<label class="form-grid__wide"><span>{labels["notes"]}</span><textarea name="notes" rows="3" maxlength="3000"></textarea></label>'
  intent_markup=''.join(detail+hidden)
  selected=re.search(r'<option value="([^"]*)" selected',intent_markup)
  default=selected[1] if selected else 'General Inquiry'
  detail=[x for x in detail if 'name="request_type"' not in x]
  hidden=[x for x in hidden if 'name="request_type"' not in x]
  choices=[('General Inquiry','Start a conversation'),('Sample','Evaluate a sample'),('TDS','Request technical information'),('Quote','Request a quotation')]
  if vi:choices=[('General Inquiry','Bắt đầu trao đổi'),('Sample','Đánh giá mẫu vật liệu'),('TDS','Yêu cầu thông tin kỹ thuật'),('Quote','Yêu cầu báo giá')]
  intent='<div class="enquiry-intent"><label><span>'+('Nội dung liên hệ' if vi else 'What would you like to discuss?')+'</span><select name="request_type">'+''.join('<option value="'+v+'"'+(' selected' if v==default else '')+'>'+escape(label)+'</option>' for v,label in choices)+'</select></label></div>'
  if not re.search(r'name="volume"',''.join(detail)):detail.append('<label><span>Quantity (optional)</span><input name="volume" maxlength="120"></label>')
  if not re.search(r'name="packing_size"',''.join(detail+hidden)):detail.append('<label><span>Packing requirements (optional)</span><input name="packing_size" maxlength="120"></label>')
  detail.append('<label class="form-grid__wide"><span>'+('Thông số kỹ thuật (không bắt buộc)' if vi else 'Technical specifications (optional)')+'</span><textarea data-quotation-specification rows="3" maxlength="1800"></textarea></label>')
  context['originating_page']=path
  if g:
   from templates.six_divisions import records
   record=next((p for p in records(g).values() if p['url']==path),None)
   from templates.six_divisions import CATEGORIES,category_url
   category=next((key for key,*_ in CATEGORIES if category_url(key)==path),None)
   if category:context['category']=category
   if record:
    context.setdefault('product',record['name'])
    context['category']=' / '.join(record['categories'])
  if path=='/applications/silica-sand-for-power-plants/':context.update(target_market='Philippines',application='Power plant / boiler bed material')
  elif 'ceramics-and-tiles' in path or vi:context.update(target_market='Vietnam',application='Ceramics and tile manufacturing')
  security=re.search(r'<div class="form-security[\s\S]*?(?=<div class="form-actions">)',markup)
  security=security[0] if security else ''
  note=re.search(r'<p class="form-note"[^>]*data-form-note[^>]*>.*?</p>',markup,re.S)
  note=note[0] if note else '<p data-form-note role="status" aria-live="polite">We’ll respond by email.</p>'
  noscript=re.search(r'<noscript>.*?</noscript>',markup,re.S)
  opening=opening.replace('data-supplier-qualification','data-conversation-form').replace('data-inquiry-form','data-inquiry-form data-conversation-context="'+escape(json.dumps(context,ensure_ascii=False),quote=True)+'"',1)
  if 'data-decorative-form' not in markup and '<option' in ''.join(detail):
   detail=[x.replace('<option value="Quote">','<option value="Quote">').replace('<option value="General Inquiry">','<option value="General Inquiry" selected>') if 'name="request_type"' in x and ' selected' not in x else x for x in detail]
  hint=('Ngữ cảnh trang được gửi kèm. Quý khách có thể điều chỉnh trong lời nhắn.' if vi else 'The page context travels with your message. You can clarify or correct it here.') if any(k!='originating_page' for k in context) else ''
  return opening+''.join(hidden)+intent+('<p class="conversation-product">'+('Sản phẩm: ' if vi else 'Product: ')+'<span data-conversation-product>'+escape(context['product'])+'</span></p>' if context.get('product') else '')+'<div class="form-grid conversation-fields">'+''.join(basic[k] for k in ['name','company','email','notes'] if k in basic)+'</div><p class="conversation-context-hint">'+hint+'</p><details class="quotation-details" data-quotation-details><summary>'+('Thêm thông tin báo giá (không bắt buộc)' if vi else 'Have an immediate requirement? Add quotation details (optional)')+'</summary><div class="form-grid">'+''.join(detail)+'</div></details>'+security+'<div class="form-actions"><button class="button button--dark" type="submit" disabled>'+('Kết nối với chúng tôi' if vi else "Let's Connect")+'</button>'+note+'</div>'+(noscript[0] if noscript else '')+'</form>'
 return re.sub(r'<form\b[^>]*>.*?</form>',form,body,flags=re.S)
