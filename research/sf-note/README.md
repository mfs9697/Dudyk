# DUDYK–SF — наукова записка

Етап S01: розділ 1 «Мотивація та мета дослідження» завершено; розділи 2–7 і додаток залишаються тезами. Основний текст перенесено з погодженого пакета Dudyk_SF_S01_LaTeX.zip. Параметр showplan у main.tex керує показом тез. Нового огляду літератури чи розрахунків на цьому етапі не виконували.

## Походження
База: revision/ijf-round1, f10e2ec25a6ac38fec60dffd75fb520c2e3ca510. Рукопис IJF та його український переклад не змінюються.

## Збирання
У каталозі research/sf-note відкрийте main.tex у TeXstudio та використовуйте XeLaTeX (двічі). Потрібні DejaVu Serif, DejaVu Sans, DejaVu Sans Mono та пакети fontspec, polyglossia. Або в PowerShell:
    xelatex -interaction=nonstopmode -halt-on-error main.tex
    xelatex -interaction=nonstopmode -halt-on-error main.tex

## Рисунки і доказові дані
Шість PNG та чотири файли evidence уже наявні у гілці після імпорту з оригінального S01 ZIP. Повторний імпорт не потрібний. `SHA256SUMS.txt` зберігає очікувані контрольні суми; `Import-SF-Assets.ps1` залишено для відновлення з оригінального архіву. Вихідні розрахункові архіви Dudyk_SF_pilot.zip і Dudyk_SF_violation.zip зберігаються окремо. Їхні коди й повні поля поки не перенесено в GitHub.

Робота триває по одному розділу. Наукові результати пілотного розрахунку ще підлягають незалежній верифікації.
