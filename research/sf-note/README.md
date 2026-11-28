# DUDYK–SF — наукова записка

Етап FINAL AUDIT: завершено математичний та редакційний аудит текстових джерел і повторне опрацювання архівних даних. Додано формулу з усуненням невизначеності при p=-1/2, контроль відкриття/замикання активної бісектриси та додаткові спектральні перевірки. Див. FINAL_AUDIT.md. Статус: готовий до локальної компіляції та візуальної перевірки перед науковим обговоренням; не оголошено готовим до журнального подання. Історичні рисунки, дані, коди та рукопис IJF не змінено.

## Походження
База: revision/ijf-round1, f10e2ec25a6ac38fec60dffd75fb520c2e3ca510. Рукопис IJF та його український переклад не змінюються.

## Збирання без TeXstudio

З кореневого каталогу репозиторію:

```powershell
powershell -ExecutionPolicy Bypass -File .\research\sf-note\Build-SF-Note.ps1
```

Результат: `research/sf-note/build/main.pdf`. Параметр `-NoOpen` вимикає автоматичне відкриття PDF.

Основний текст і формули використовують STIX Two Text та STIX Two Math, як у статті про кривину тріщини (CrackFromHoleLEFM, `paper/ukrainian_review/main_ua.tex`, commit `1102f541d425752b383a176b60b17a15e6781b8e`). Потрібні ті самі OTF-шрифти, доступні XeLaTeX, та пакет unicode-math. DejaVu Sans і DejaVu Sans Mono залишені для допоміжного беззарубкового та моноширинного тексту; основного тексту і формул вони не стосуються.

## Рисунки і доказові дані
Шість PNG та чотири файли evidence уже наявні у гілці після імпорту з оригінального S01 ZIP. Повторний імпорт не потрібний. `SHA256SUMS.txt` зберігає очікувані контрольні суми; `Import-SF-Assets.ps1` залишено для відновлення з оригінального архіву. Вихідні розрахункові архіви Dudyk_SF_pilot.zip і Dudyk_SF_violation.zip зберігаються окремо. Їхні коди й повні поля поки не перенесено в GitHub.

Наукові результати пілотного розрахунку ще підлягають незалежній верифікації МСЕ. Остаточне позиціонування відносно літератури потребує окремого дослідження.

## Відтворення контрольних розрахунків

Потрібні Python, NumPy, SciPy, Matplotlib. Первинні архіви зберігаються окремо від Git:
- Dudyk_SF_pilot.zip: SHA-256 5d4729e7aa825d80d88eafc1e26da71c9d1a6ec0d598dbf1a2570b2b06dbb6b7
- Dudyk_SF_violation.zip: SHA-256 4ae2671f488e4369ae96fb43fbe44ee1a1bc177336dc7635d2f9a41a4cb82812
- axis.py: SHA-256 171445d9ea0a421621d48ee2dc2cef5f45a112c54cb01aa2f428cb4b6bee549c

Запускати з каталогу research/sf-note, замінивши шляхи до архівів на фактичні:

```powershell
python verification/check_s03_spectra.py PATH_TO_PILOT_ZIP
python verification/check_s04_pole.py PATH_TO_PILOT_ZIP evidence/axis_profile.csv
python verification/check_s05_domains.py PATH_TO_VIOLATION_ZIP
python verification/check_sa_moments.py PATH_TO_PILOT_ZIP
python verification/check_final_spectra.py PATH_TO_PILOT_ZIP
```

Для повторного запуску первинних програм розпакувати архіви в окремі робочі каталоги, не перезаписуючи архівні дані. У пілотному каталозі послідовно запускати stress_pilot.py, refine_pilot.py; для профілю покласти axis.py поряд зі stress_pilot.py; у каталозі дослідження перевищення запускати violation.py та plot_violation.py. Первинні програми записують результати у свої робочі каталоги. Перевірні скрипти не замінюють незалежного МСЕ-розрахунку. Повний запуск усіх первинних програм і перевірних оболонок на чистій машині ще не проведено.
