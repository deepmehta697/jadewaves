"""Reusable application pages in the existing Material Ledger design system.

Visual: full-width industrial photography, ivory technical reading areas, jade.
Content: application -> selection -> evidence -> evaluation -> technical enquiry.
Interaction: existing reveal/hover motion, native FAQ disclosure, intent-aware CTAs.
"""
from html import escape as e
from templates import material_layout
from templates import application_quartz_grades
from templates.application_content import POWER_PATH, QUARTZ_PATH, VI_PATH, PAGES

PHOTO_CREDITS = {
 'power-plant-boiler-application-reference':('Tiia Monto','https://commons.wikimedia.org/wiki/File:Biomass_power_plant.jpg','https://creativecommons.org/licenses/by-sa/3.0/','CC BY-SA 3.0'),
 'ceramic-forming-sevres-application-reference':('Coyau','https://commons.wikimedia.org/wiki/File:S%C3%A8vres_-_Grand_atelier_-_calibrage_022.jpg','https://creativecommons.org/licenses/by-sa/3.0/','CC BY-SA 3.0'),
}
UI = {
 'en':dict(share='Share Your Technical Requirements',sample='Request Sample Evaluation',
  overview='Overview',specs='Technical requirements',evaluation='Sample evaluation',enquiry='Technical enquiry',
  references='Product & technical references',sample_title='Sample Evaluation Process',
  faq='Application questions',faq_title='Frequently Asked Questions',
  relationship='Know us before you need us.',relationship_copy='You can keep your current supplier and start a technical conversation with us. Share your requirements, review material options and agree samples for evaluation before your next purchasing requirement arises.',
  complementary_links=('Feldspar','Kaolin & china clay'),photo_change='Resized; displayed as a crop. Application reference, not a Jade Waves facility.',
  form_title='Let’s discuss your technical requirements.',form_copy='Share your specification or begin with a sample evaluation. Only your name and email are required.'),
 'vi':dict(share='Chia sẻ yêu cầu kỹ thuật',sample='Đề nghị mẫu đánh giá',
  overview='Tổng quan',specs='Yêu cầu kỹ thuật',evaluation='Đánh giá mẫu',enquiry='Trao đổi kỹ thuật',
  references='Tài liệu sản phẩm & kỹ thuật',sample_title='Quy trình đánh giá mẫu',
  faq='Câu hỏi về ứng dụng',faq_title='Câu hỏi thường gặp',
  relationship='Know us before you need us.',relationship_copy='Quý khách có thể tiếp tục làm việc với nhà cung cấp hiện tại và bắt đầu trao đổi kỹ thuật với chúng tôi. Hãy chia sẻ yêu cầu, xem xét vật liệu và thỏa thuận mẫu đánh giá trước nhu cầu mua tiếp theo; không cần đặt hàng ngay.',
  complementary_links=('Feldspar','Kaolin / cao lanh'),photo_change='Đã thu nhỏ; hiển thị cắt khung. Ảnh tham khảo ứng dụng, không phải cơ sở của Jade Waves.',
  form_title='Cùng trao đổi yêu cầu kỹ thuật.',form_copy='Chia sẻ thông số hoặc bắt đầu bằng đề nghị mẫu đánh giá. Chỉ họ tên và email là bắt buộc.'),
}


def paragraphs(items):
    return ''.join(f'<p>{e(p)}</p>' for p in items)


def heading(eyebrow, title, level=2):
    return f'<p class="ml-eyebrow">{e(eyebrow)}</p><h{level}>{e(title)}</h{level}>'


def cta(label, request, light=False):
    return f'<a class="button button--{"light" if light else "dark"}" href="#contact" data-set-request="{request}" data-application-cta="{request}">{e(label)} <span aria-hidden="true">↗</span></a>'


def language_links(p):
    if p['key'] != 'quartz': return ''
    return f'''<nav class="app-language" aria-label="{'Ngôn ngữ' if p['lang']=='vi' else 'Language'}">
      <a href="{QUARTZ_PATH}" lang="en" hreflang="en" {'aria-current="page"' if p['lang']=='en' else ''}>English</a>
      <a href="{VI_PATH}" lang="vi" hreflang="vi" {'aria-current="page"' if p['lang']=='vi' else ''}>Tiếng Việt</a></nav>'''


def localized_chrome(markup, lang):
    markup = markup.replace('Before you need us, know us.', 'Know us before you need us.')
    if lang != 'vi': return markup
    text = {
      'Skip to content':'Đến nội dung chính','Products':'Sản phẩm','Working with us':'Hợp tác với chúng tôi',
      'Our company':'Về chúng tôi','Contact':'Liên hệ','Downloads':'Tài liệu',
      'Request a specification':'Yêu cầu thông số','Menu':'Danh mục','Close':'Đóng',
      'Export desk':'Liên hệ xuất khẩu','Explore':'Khám phá','Product ranges':'Danh mục sản phẩm',
      'Export markets':'Thị trường','Operations':'Đóng gói & giao hàng','Meet Deep Mehta':'Gặp Deep Mehta',
      'Buyer notes':'Hướng dẫn mua hàng','Privacy policy':'Chính sách bảo mật',
      'Terms &amp; disclaimer':'Điều khoản & thông tin sử dụng','Industrial Materials &amp; Piping Products':'Vật liệu công nghiệp & sản phẩm đường ống',
      'Primary':'Điều hướng chính','Mobile primary':'Điều hướng trên điện thoại','Footer':'Cuối trang','Legal':'Pháp lý',
      'Open navigation':'Mở điều hướng','Close navigation':'Đóng điều hướng',
      'Chat with Jade Waves Enterprise on WhatsApp (opens in a new tab)':'Trao đổi với Jade Waves Enterprise qua WhatsApp (mở thẻ mới)',
    }
    # Replace only labels/text, leaving the existing routes and control hooks intact.
    for old,new in text.items():
        markup=markup.replace('>'+old+'<','>'+new+'<').replace('>'+old+' →<','>'+new+' →<')
        markup=markup.replace('aria-label="'+old+'"','aria-label="'+new+'"')
    markup=markup.replace('Near Mundra Port · Gujarat, India','Gần cảng Mundra · Gujarat, Ấn Độ')
    markup=markup.replace('Jade Waves Enterprise home','Trang chủ Jade Waves Enterprise')
    markup=markup.replace('data-menu-toggle', 'data-menu-toggle data-menu-open-label="Mở điều hướng" data-menu-close-label="Đóng điều hướng"')
    return markup


def inquiry_form(g,p,u):
    form=material_layout.render_form(g,p['product'])
    form=form.replace("Let's start a conversation.",e(u['form_title']))
    form=form.replace("Whether you're sourcing today or exploring future supply options, I'd be happy to hear from you.",e(u['form_copy']))
    form=form.replace('COA &amp; TDS · 50 kg / jumbo bags · FCL handling',
        'Thông số, mẫu và điều kiện giao hàng được thống nhất theo yêu cầu.' if p['lang']=='vi' else 'Technical references, samples and shipment requirements are agreed for your enquiry.')
    form=form.replace('data-inquiry-form ',f'data-inquiry-form data-application-inquiry="{p["key"]}" data-inquiry-language="{p["lang"]}" ')
    form=form.replace('<option value="TDS">','<option value="TDS" selected>')
    form=form.replace('placeholder="End use or industry"',f'value="{e(p["form_application"])}" placeholder="End use or industry"')
    form=form.replace('placeholder="Chemistry, grain size or other specification points"',f'placeholder="{e(p["form_placeholder"])}"')
    form=form.replace('>Send requirement ↗<','>'+('Gửi yêu cầu ↗' if p['lang']=='vi' else 'Send Technical Enquiry ↗')+'<')
    if p['lang']=='vi':
        form=form.replace('Managing Partner, Jade Waves Enterprise','Đối tác điều hành, Jade Waves Enterprise')
        form=form.replace('Near Mundra Port · Gujarat, India','Gần cảng Mundra · Gujarat, Ấn Độ')
        translations={
         'Export desk':'Trao đổi kỹ thuật','Managing Partner':'Đối tác điều hành','Meet Deep Mehta':'Gặp Deep Mehta',
         'Material':'Vật liệu','Request':'Nội dung yêu cầu','Quote':'Báo giá','Sample':'Mẫu đánh giá',
         'Technical data sheet':'Thông số kỹ thuật','General inquiry':'Trao đổi chung','Application':'Ứng dụng',
         'Country / destination port':'Quốc gia / cảng đến','Volume':'Số lượng','Preferred packing':'Đóng gói mong muốn',
         'Target specification / requirement':'Yêu cầu kỹ thuật / chỉ tiêu mục tiêu','Your name':'Họ tên',
         'Company':'Công ty','Email':'Email','Phone / WhatsApp':'Điện thoại / WhatsApp',
         'Protected by Google reCAPTCHA.':'Được bảo vệ bởi Google reCAPTCHA.',
         'We’ll review your requirement and respond by email.':'Chúng tôi sẽ xem xét yêu cầu và phản hồi qua email.',
         'Please send your requirement directly to':'Vui lòng gửi yêu cầu trực tiếp đến',
         'Online inquiry is currently unavailable. Please contact the export desk directly.':'Biểu mẫu hiện chưa khả dụng. Vui lòng liên hệ trực tiếp.',
        }
        for old,new in translations.items():
            form=form.replace('>'+old+'<','>'+new+'<').replace('>'+old+' <span','>'+new+' <span')
            form=form.replace('>'+old+' ','>'+new+' ')
        for old,new in {'End use or industry':'Mục đích sử dụng hoặc ngành','Country or discharge port':'Quốc gia hoặc cảng dỡ hàng',
          'Trial or monthly tonnage':'Lượng thử hoặc lượng hàng tháng','50 kg / jumbo bags / custom':'Bao jumbo hoặc yêu cầu khác',
          'Full name':'Họ và tên','Company name':'Tên công ty','Country code and number':'Mã quốc gia và số điện thoại'}.items():
            form=form.replace('placeholder="'+old+'"','placeholder="'+new+'"')
        form=form.replace('value="Quartz Sand" maxlength="120" readonly', 'value="Cát / bột thạch anh" maxlength="120" readonly')
        # Keep the submitted/analytics catalogue identity in English.
        form=form.replace('name="product" value="Cát / bột thạch anh"','value="Cát / bột thạch anh"')
        form=form.replace('<input type="hidden" name="company_website"', '<input type="hidden" name="product" value="Quartz Sand"><input type="hidden" name="company_website"')
        form=form.replace(' or <a href="tel:', ' hoặc <a href="tel:')
    return '<section class="ml-section app-contact">'+form+'</section>'


def render(g,path):
    p=PAGES[path];u=dict(UI[p['lang']]);vi=p['lang']=='vi'
    if p['key']=='power': u['share']='Share Your Bed Material Specifications'
    translated_tagline='<p lang="vi">Hãy tìm hiểu chúng tôi trước khi quý khách cần.</p>' if vi else ''
    hero=f'''<section class="ml-hero app-hero app-hero--{p['key']}" aria-labelledby="page-heading">
      <img class="ml-hero-media" src="/assets/applications/{p['image']}-1200.webp" srcset="/assets/applications/{p['image']}-640.webp 640w, /assets/applications/{p['image']}-1200.webp 1200w, /assets/applications/{p['image']}-1920.webp {'1616' if p['key']=='power' else '1920'}w" sizes="100vw" width="{'1616' if p['key']=='power' else '1920'}" height="{'993' if p['key']=='power' else '1280'}" alt="{e(p['alt'])}" fetchpriority="high" loading="eager" decoding="async">
      <div class="ml-hero-overlay" aria-hidden="true"></div><div class="ml-container app-hero-inner">
      <div class="app-hero-top"><a href="/products/{'silica-sand' if p['key']=='power' else 'quartz-sand-for-ceramics'}/">← {'Danh mục vật liệu' if vi else 'Material range'}</a>{language_links(p)}</div>
      <div class="app-hero-copy" data-reveal><p class="ml-eyebrow">Jade Waves Enterprise / {e(p['eyebrow'])}</p>
      <h1 id="page-heading">{e(p['h1'])}</h1><p class="app-hero-description">{e(p['intro'])}</p>
      <div class="app-actions">{cta(u['share'],'TDS',True)}{cta(u['sample'],'Sample',True)}</div>
      <p class="app-hero-tagline">Know us before you need us.</p>{translated_tagline}</div></div></section>'''
    jump_items=[('overview',u['overview'])]
    if p['key']=='quartz':
        jump_items.append(('material-grades','Cỡ hạt & thông số' if vi else 'Grades & specifications'))
    jump_items.extend((key,u[label]) for key,label in ([('technical-requirements','specs')] if p['key']=='quartz' else [])+[('sample-evaluation','evaluation'),('contact','enquiry')])
    jump='<nav class="app-jump ml-container" aria-label="'+('Nội dung trang' if vi else 'On this page')+'">'+''.join(f'<a href="#{key}">{e(label)}</a>' for key,label in jump_items)+'</nav>'
    eye,title,paras=p['overview']
    uses_title,items=p['uses']
    use_items=''.join(f'<article data-reveal><span class="app-number">{i:02d}</span><h3>{e(title)}</h3><p>{e(copy)}</p></article>' for i,(title,copy) in enumerate(items,1))
    if p['key']=='quartz':
        body=hero+jump+f'<section class="ml-section" id="overview"><div class="ml-container"><div class="app-intro"><div data-reveal>{heading(eye,uses_title)}</div><div class="app-prose" data-reveal>{paragraphs(paras)}</div></div><div class="app-use-list">{use_items}</div></div></section>'
    else:
        body=hero+jump+f'<section class="ml-section" id="overview"><div class="ml-container app-intro"><div data-reveal>{heading(eye,title)}</div><div class="app-prose" data-reveal>{paragraphs(paras)}</div></div></section>'
        body+=f'<section class="ml-section app-use-section"><div class="ml-container">{heading(p["eyebrow"],uses_title)}<div class="app-use-list">{use_items}</div></div></section>'
    if p['key']=='quartz':
        body+=application_quartz_grades.render(p['lang'],'powder')
    rows=''.join('<tr>'+''.join(f'<{tag}'+(' scope="row"' if i==0 else '')+'>'+e(cell)+f'</{tag}>' for i,(tag,cell) in enumerate(zip(['th','td','td'],row)))+'</tr>' for row in p['parameters'])
    grade_section=f'''<section class="ml-section app-grade-section" id="{'material-grades' if p['key']=='quartz' else 'technical-requirements'}"><div class="ml-container">
      <div class="app-section-head" data-reveal>{heading('Thông số & đánh giá' if vi else 'Specification & evaluation',p['selection_title'])}<p>{e(p['selection_intro'])}</p></div>
      {application_quartz_grades.render(p['lang'],'grits') if p['key']=='quartz' else ''}
      <div class="app-selection-review" {'id="technical-requirements"' if p['key']=='quartz' else ''}><div class="app-table-wrap" tabindex="0" role="region" aria-label="{e(p['selection_title'])}"><table class="app-table"><caption>{e(p['selection_title'])}</caption><thead><tr>{''.join('<th scope="col">'+e(c)+'</th>' for c in p['columns'])}</tr></thead><tbody>{rows}</tbody></table></div></div>
      <div class="app-details">'''+''.join(f'<article data-reveal>{heading(eye,title,3)}<p>{e(copy)}</p></article>' for eye,title,copy in p['details'])+'</div></div></section>'
    if p['key']=='quartz':body+=grade_section
    if p['key']=='power':
        body+=f'<section class="ml-section" id="bed-loading"><div class="ml-container app-intro"><div data-reveal>{heading("Plant requirements",p["loading_title"])}</div><div class="app-prose" data-reveal>{paragraphs(p["loading"])}</div></div></section>'
    body+=f'<section class="ml-section app-quality" id="quality-assurance"><div class="ml-container app-intro"><div data-reveal>{heading("Cơ sở nghiệm thu" if vi else "Acceptance basis",p["quality_title"],2)}<p>{e(p["quality_intro"])}</p></div><ol class="app-checks">'+''.join(f'<li data-reveal><h3>{e(title)}</h3><p>{e(copy)}</p></li>' for title,copy in p['quality'])+'</ol></div></section>'
    if p['key']=='power':
        body+=f'<section class="ml-section app-partner" id="supply-partner"><div class="ml-container app-intro"><div data-reveal>{heading("Supply from India",p["partner_title"])}</div><div class="app-prose" data-reveal><p>{e(p["partner_intro"])}</p></div></div></section>'
    if 'complementary' in p:
        title,copy=p['complementary']
        body+=f'<section class="ml-section app-complementary"><div class="ml-container app-intro"><h2 data-reveal>{e(title)}</h2><div class="app-prose" data-reveal><p>{e(copy)}</p><div class="app-resource-links">'+''.join(f'<a href="/products/{slug}/">{e(label)} ↗</a>' for slug,label in zip(['feldspar','kaolin--china-clay'],u['complementary_links']))+'</div></div></div></section>'
    body+=f'''<section class="ml-section" id="packing"><div class="ml-container app-packing"><figure data-reveal><img src="/assets/homepage-photography/bulk-bags-1280.webp" width="1280" height="720" alt="{'Bao jumbo trong khu vực chuẩn bị hàng' if vi else 'Bulk bags in a material handling yard'}" loading="lazy" decoding="async"></figure><div data-reveal>{heading('Từ Ấn Độ' if vi else 'Supply from India',p['packing_title'],3)}<p>{e(p['packing'])}</p></div></div></section>'''
    body+=f'<section class="ml-section app-market" id="destination"><div class="ml-container app-intro"><div data-reveal>{heading("Trao đổi theo thị trường" if vi else "Destination planning",p["market_title"])}</div><div class="app-prose" data-reveal>{paragraphs(p["market"])}</div></div></section>'
    body+=f'<section class="ml-section app-relationship"><div class="ml-container" data-reveal>{heading("Jade Waves Enterprise",u["relationship"])}<p>{e(u["relationship_copy"])}</p>{translated_tagline}<div class="app-actions">{cta(u["share"],"TDS",True)}{cta(u["sample"],"Sample",True)}</div></div></section>'
    body+=f'<section class="ml-section" id="sample-evaluation"><div class="ml-container">{heading(u["evaluation"],u["sample_title"])}<ol class="app-steps">'+''.join(f'<li data-reveal><span class="app-number">{i:02d}</span><h3>{e(title)}</h3><p>{e(copy)}</p></li>' for i,(title,copy) in enumerate(p['sample_steps'],1))+'</ol></div></section>'
    body+=f'<section class="ml-section app-faq" id="application-faq"><div class="ml-container app-intro"><div>{heading(u["faq"],u["faq_title"])}</div><div class="ml-faq-list">'+''.join(f'<details class="ml-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in p['faqs'])+'</div></div></section>'
    body+='<section class="ml-section app-references"><div class="ml-container"><h3>'+e(u['references'])+'</h3><div class="app-resource-links">'+''.join(f'<a href="{href}"'+(' target="_blank" rel="noopener"' if href.endswith('.pdf') else '')+'>'+e(label)+' ↗</a>' for label,href in p['links'])+'</div></div></section>'
    body+=inquiry_form(g,p,u)
    author,source,license_url,license_name=PHOTO_CREDITS[p['image']]
    body+=f'<div class="ml-container app-photo-credit"><a href="{source}" target="_blank" rel="noopener">{e(p["photo"])} · {e(author)}</a> · <a href="{license_url}" target="_blank" rel="noopener">{license_name}</a>. {e(u["photo_change"])}</div>'
    nav=localized_chrome(g['nav_html'](),p['lang']);footer=localized_chrome(g['footer_html'](),p['lang'])
    schema=[{'@context':'https://schema.org','@type':'WebPage','@id':g['BASE_URL']+path+'#page','name':p['h1'],'description':p['description'],'url':g['BASE_URL']+path,'inLanguage':p['lang'],'about':{'@type':'Thing','name':p['h1']},'isPartOf':{'@type':'WebSite','url':g['BASE_URL']+'/','name':'Jade Waves Enterprise'}},
      {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Trang chủ' if vi else 'Home','item':g['BASE_URL']+'/'},{'@type':'ListItem','position':2,'name':p['h1'],'item':g['BASE_URL']+path}]}]
    # Application guidance is a WebPage, not a fabricated standalone product,
    # certification, Offer, review or industrial project case study.
    html=g['page_shell'](p['title'],p['description'],path,nav+'<main id="main-content">'+body+'</main>'+footer,schema,'page-ledger page-application')
    extra=f'<link rel="stylesheet" href="assets/applications/applications.css?v={g["BUILD_VERSION"]}"><script defer src="assets/applications/applications.js?v={g["BUILD_VERSION"]}"></script><meta property="og:locale" content="{"vi_VN" if vi else "en_GB"}">'
    if p['key']=='quartz':
        extra+=''.join(f'<link rel="alternate" hreflang="{lang}" href="{g["BASE_URL"]}{url}">' for lang,url in [('en',QUARTZ_PATH),('vi',VI_PATH),('x-default',QUARTZ_PATH)])
    html=html.replace('</head>',extra+'</head>').replace('<html lang="en">',f'<html lang="{p["lang"]}">')
    # New pages need the enhanced shared form runtime even for returning visitors
    # with the previous production script cached under the site's base version.
    html=html.replace(f'src="script.js?v={g["BUILD_VERSION"]}"',f'src="script.js?v={g["BUILD_VERSION"]}-applications1"')
    if vi:html=html.replace('https://www.google.com/recaptcha/api.js','https://www.google.com/recaptcha/api.js?hl=vi')
    return html


def contextual_link(slug, lang='en'):
    path=POWER_PATH if slug=='silica-sand' else QUARTZ_PATH if slug in {'quartz-sand-for-ceramics','feldspar','kaolin--china-clay'} else None
    if not path:return ''
    label='Silica sand for power plants: boiler bed evaluation' if slug=='silica-sand' else 'Quartz sand for ceramics and tiles: specifications and evaluation'
    return f'<div class="ml-container application-crosslink"><p><a href="{path}">{label} ↗</a></p></div>'
