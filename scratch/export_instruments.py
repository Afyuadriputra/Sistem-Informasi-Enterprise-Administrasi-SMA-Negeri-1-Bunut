import os
import sys

sys.path.append(os.path.abspath('scratch'))
from content_appendices import APPENDICES_DATA

out_dir = 'docs/tesis/instruments'
os.makedirs(out_dir, exist_ok=True)

filenames = [
    'lampiran_01_pedoman_observasi.md',
    'lampiran_02_pedoman_wawancara.md',
    'lampiran_03_instrumen_validasi_ea.md',
    'lampiran_04_instrumen_uat.md',
    'lampiran_05_kuesioner_sus.md',
    'lampiran_06_skenario_black_box.md',
    'lampiran_07_form_efisiensi_waktu.md',
    'lampiran_08_form_konsistensi_data.md',
    'lampiran_09_traceability_matrix.md',
    'lampiran_10_katalog_diagram_artefak.md',
    'lampiran_11_protokol_perizinan_etik.md'
]

for app, fname in zip(APPENDICES_DATA, filenames):
    p = os.path.join(out_dir, fname)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(f"# LAMPIRAN {app['num']} — {app['title'].upper()}\n\n")
        f.write(f"{app['intro']}\n\n")
        if 'tables' in app:
            for t in app['tables']:
                f.write(f"### {t['caption']}\n\n")
                f.write('| ' + ' | '.join(t['headers']) + ' |\n')
                f.write('| ' + ' | '.join(['---'] * len(t['headers'])) + ' |\n')
                for r in t['rows']:
                    f.write('| ' + ' | '.join(r) + ' |\n')
                f.write('\n')
        if 'subsections' in app:
            for sub in app['subsections']:
                f.write(f"### {sub['subtitle']}\n\n")
                if 'questions' in sub:
                    for q in sub['questions']:
                        f.write(f"{q}\n\n")
                if 'text' in sub:
                    f.write(f"{sub['text']}\n\n")
    print(f"Exported: {fname}")

print("All standalone instrument files exported successfully!")
