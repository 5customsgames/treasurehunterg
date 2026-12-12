from pathlib import Path
p=Path('work/check_title.py');s=p.read_text(encoding='utf-8').replace("('alpha21_credit_text_final',128),('alpha21_credit_text_up',120)","('alpha21_credit_text_final',120),('alpha21_credit_text_up',128)");p.write_text(s,encoding='utf-8')
