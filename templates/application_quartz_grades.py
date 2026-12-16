"""Quartz references transcribed from the user's two screenshots, 16 Dec 2026.

Visual thesis: real sample photographs in an open, ivory-and-jade material ledger.
Content: premium grit photographs/table, then powder photograph/table, before the
existing selection guidance. Interaction: existing section reveals, focusable
horizontal comparison tables and the site's established CTA hover treatment.
These Premium references are not assigned to the existing Q1/Q2 grade documents.
"""
from html import escape as e

GRITS = [
    ('0.1–0.4 mm', 'quartz-premium-01-04', '>99.5%', '0.02%', '0.01%', '≥92', '0.30', '≤1', '≥82'),
    ('0.3–0.7 mm', 'quartz-premium-03-07', '>99.5%', '0.02%', '0.01%', '≥90', '0.30', '≤1', '≥75'),
    ('0.6–1.2 mm', 'quartz-premium-06-12', '>99.5%', '0.02%', '0.01%', '≥86', '0.20', '≤1', '≥70'),
    ('1.2–2.5 mm', 'quartz-premium-12-25', '>99.5%', '0.02%', '0.01%', '≥75', '0.40', '≤1.5', '≥55'),
]
POWDERS = [
    ('150 Mesh', '>99.5%', '0.02%', '0.01%', '≥83'),
    ('325 Mesh', '>99.5%', '0.02%', '0.01%', '≥80'),
]

UI = {
    'en': dict(eyebrow='Material grades', title='Premium quartz grits',
        intro='Compare four Premium grit sizes and two quartz powder options for evaluation in your ceramic formulation.',
        size='Grit size', grade='Grade', premium='Premium', chemistry='Chemical analysis',
        physical='Physical analysis', whiteness='Whiteness', specifications='Specifications',
        grits_caption='Premium quartz grits — size, chemistry and physical reference values',
        powder_title='Quartz Powder for Ceramic Manufacturing', powder_size='Powder size', powder_caption='Quartz powder — 150 and 325 mesh specifications',
        powder_copy='For quartz powder for tiles, compare the supplied 150 and 325 mesh references with your required fineness, sieve/residue method and firing trials.',
        powder_intro='150 mesh / 325 mesh', photo='Premium quartz grits sample, ',
        powder_alt='Quartz powder sample for 150 and 325 mesh references',
        scroll='Scroll horizontally to compare all parameters.',
        note='Confirm the selected grade, particle distribution and test methods before sample evaluation. L, A, B and whiteness are reference values; assess fired performance in your own formulation.'),
    'vi': dict(eyebrow='Các cấp vật liệu', title='Hạt thạch anh cao cấp',
        intro='Đối chiếu bốn cỡ hạt Premium và hai lựa chọn bột thạch anh để đánh giá trong phối liệu gốm sứ của nhà máy.',
        size='Cỡ hạt', grade='Cấp vật liệu', premium='Cao cấp', chemistry='Phân tích hóa học',
        physical='Phân tích vật lý', whiteness='Độ trắng', specifications='Thông số kỹ thuật',
        grits_caption='Hạt thạch anh cao cấp — cỡ hạt, thành phần hóa học và chỉ tiêu vật lý tham khảo',
        powder_title='Bột thạch anh cho sản xuất gốm sứ', powder_size='Độ mịn', powder_caption='Thông số bột thạch anh — 150 và 325 mesh',
        powder_copy='Khi lựa chọn bột thạch anh cho gạch men, đối chiếu các thông số 150 và 325 mesh đã cung cấp với độ mịn yêu cầu, phương pháp sàng hoặc lượng sót và kết quả thử nung.',
        powder_intro='150 mesh / 325 mesh', photo='Mẫu hạt thạch anh cao cấp, cỡ ',
        powder_alt='Mẫu bột thạch anh cho các lựa chọn 150 và 325 mesh',
        scroll='Cuộn ngang để đối chiếu đầy đủ các thông số.',
        note='Xác nhận cấp vật liệu, phân bố cỡ hạt và phương pháp thử trước khi đánh giá mẫu. L, A, B và độ trắng là các giá trị tham khảo; cần đánh giá kết quả nung trong phối liệu của nhà máy.'),
}


def render(lang, part='all'):
    u = UI[lang]
    pictures = ''.join(
        f'<figure><img src="assets/applications/{name}.webp" width="560" height="373" '
        f'alt="{e(u["photo"] + size)}" loading="lazy" decoding="async">'
        f'<figcaption>{e(size)}</figcaption></figure>' for size, name, *_ in GRITS)
    grit_rows = ''.join(
        '<tr><th scope="row">'+e(row[0])+'</th><td>'+e(u['premium'])+'</td>'+
        ''.join('<td>'+e(value)+'</td>' for value in row[2:])+'</tr>' for row in GRITS)
    powder_rows = ''.join(
        '<tr><th scope="row">'+e(row[0])+'</th>'+
        ''.join('<td>'+e(value)+'</td>' for value in row[1:])+'</tr>' for row in POWDERS)
    formulas = '<th scope="col">SiO<sub>2</sub></th><th scope="col">Al<sub>2</sub>O<sub>3</sub></th><th scope="col">Fe<sub>2</sub>O<sub>3</sub></th>'
    grits=f'''<div class="app-grit-reference" aria-labelledby="quartz-grits-heading">
        <h3 id="quartz-grits-heading">{e(u['title'])}</h3>
        <div class="app-grade-photos" data-reveal>{pictures}</div>
        <p class="app-grade-table-heading">{e(u['specifications'])}</p>
        <p class="app-grade-scroll-hint">{e(u['scroll'])}</p>
        <div class="app-table-wrap app-grade-table-wrap" tabindex="0" role="region" aria-labelledby="grits-table-caption">
          <table class="app-table app-grade-table"><caption id="grits-table-caption">{e(u['grits_caption'])}</caption>
            <thead><tr><th scope="col" rowspan="2">{e(u['size'])}</th><th scope="col" rowspan="2">{e(u['grade'])}</th>
              <th scope="colgroup" colspan="3">{e(u['chemistry'])}</th><th scope="colgroup" colspan="4">{e(u['physical'])}</th></tr>
              <tr>{formulas}<th scope="col">L</th><th scope="col">A</th><th scope="col">B</th><th scope="col">{e(u['whiteness'])}</th></tr></thead>
            <tbody>{grit_rows}</tbody></table></div>
        <p class="app-grade-note">{e(u['note'])}</p></div>'''
    powder=f'''<section class="ml-section app-grade-section" id="quartz-powder"><div class="ml-container app-powder-grade">
          <figure data-reveal><img src="assets/applications/quartz-powder-150-325.webp" width="600" height="400"
            alt="{e(u['powder_alt'])}" loading="lazy" decoding="async"><figcaption>{e(u['powder_intro'])}</figcaption></figure>
          <div class="app-powder-details" data-reveal><p class="ml-eyebrow">{e(u['specifications'])}</p><h2>{e(u['powder_title'])}</h2>
            <p class="app-powder-copy">{e(u['powder_copy'])}</p>
            <p class="app-grade-scroll-hint">{e(u['scroll'])}</p>
            <div class="app-table-wrap app-grade-table-wrap" tabindex="0" role="region" aria-labelledby="powder-table-caption">
              <table class="app-table app-grade-table app-powder-table"><caption id="powder-table-caption">{e(u['powder_caption'])}</caption>
                <thead><tr><th scope="col" rowspan="2">{e(u['powder_size'])}</th><th scope="colgroup" colspan="3">{e(u['chemistry'])}</th><th scope="colgroup">{e(u['physical'])}</th></tr>
                  <tr>{formulas}<th scope="col">{e(u['whiteness'])}</th></tr></thead><tbody>{powder_rows}</tbody></table></div>
          </div></div></section>'''
    return grits if part=='grits' else powder if part=='powder' else grits+powder
