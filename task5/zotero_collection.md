# Коллекция Zotero для задания 5: «Dose error lithography»

Статус: подготовлено и повторно проверено локально 2026-12-16; в Zotero и GitHub не загружено.

Инструкция: создать коллекцию «Dose error lithography» в Zotero и добавить каждую статью через «Add Item(s) by Identifier» по DOI из таблицы. DOI вводить по одному или списком через запятую. После импорта сверить название, авторов и год с таблицей. Не импортировать по сокращённому названию, чтобы не получить другую статью.

Все 9 записей проверены через академический поиск и страницы издателей/библиографических баз. Полный текст скачан только для открытой конференционной версии Mack et al. 2022 года. Для остальных работ обзор опирается на официальные аннотации и доступные фрагменты; это ограничение указано в related_work.md.

| № | Статья | DOI для импорта | Роль в обзоре | Проверенный доступ |
|---|---|---|---|---|
| 1 | Stine B.E., Boning D.S., Chung J.E. — Analysis and decomposition of spatial variation in integrated circuit processes and devices. IEEE Transactions on Semiconductor Manufacturing 10(1), 24–41, 1997 | 10.1109/66.554480 | Базовая работа по анализу и пространственной декомпозиции вариации | Полный текст не получен; найденная архивная ссылка вернула ограничение доступа, Semantic Scholar также не даёт открытого PDF |
| 2 | Zhang Q., Poolla K., Spanos C.J. — Across Wafer Critical Dimension Uniformity Enhancement Through Lithography and Etch Process Sequence: Concept, Approach, Modeling, and Experiment. IEEE Transactions on Semiconductor Manufacturing 20(4), 488–505, 2007 | 10.1109/TSM.2007.907627 | Эмпирические модели и компенсация систематической CDU через PEB-профили | Официальная аннотация и фрагменты IEEE доступны; полный текст не получен |
| 3 | Lee S.-W., Leunissen L.H.A. et al. — Analysis method to determine and characterize the mask mean-to-target and uniformity specification. Proc. SPIE 6281, 2006 | 10.1117/12.692804 | Спецификации маски MTT/uniformity и их связь с MEEF, dose sensitivity и CDU | Доступен сокращённый аннотационный фрагмент; полный текст не получен |
| 4 | Iwase K. et al. — A novel strategy of lithography-error-budget optimization for the 65-nm node: mask specifications for hyper-NA imaging. Proc. SPIE 5992, 2005 | 10.1117/12.632021 | Количественная связь mask CD tolerance и DOF margin | Официальная аннотация SPIE доступна; полный текст не получен |
| 5 | Lorusso G.F., Mao M., Reijnen L. et al. — Influence of etch process on contact hole local critical dimension uniformity in extreme-ultraviolet lithography. Proc. SPIE 9425, 2015 | 10.1117/12.2085722 | Вложенная декомпозиция LCDU на mask, shot noise и metrology | Официальная аннотация NASA ADS/SPIE доступна; полный текст не получен |
| 6 | Postnikov S.V., Hector S., Garza C., Peters R., Ivin V. — Critical dimension control in optical lithography. Microelectronic Engineering 69(2–4), 452–458, 2003 | 10.1016/S0167-9317(03)00334-4 | Монте-Карло бюджет CD по характеристикам дозы, фокуса и маски | Аннотация и содержательные фрагменты ScienceDirect доступны; полный текст не получен |
| 7 | Mack C.A., Yannuzzi J., Lorusso G. et al. — Probabilistic process window: a new approach to focus-exposure analysis. Journal of Micro/Nanopatterning, Materials, and Metrology 22(2), 021007, 2023 | 10.1117/1.JMM.22.2.021007 | Вероятностное процессное окно с учётом ошибок дозы, фокуса и метрологии | Открыт полный текст конференционной версии 2022 года, DOI 10.1117/12.2614445: https://www.fractilia.com/s/SPIE-2022-Probabilistic-Process-Window-k9cn.pdf |
| 8 | Bourov A., Postnikov S.V., Lucas K. — Lithographic process window analysis by statistical means. Proc. SPIE 4689, 2002 | 10.1117/12.473487 | Статистическое окно Megastat, Cp/Cpk, ACLV/AWLV по FEM и ошибкам дозы/фокуса | Официальная аннотация SPIE/NASA ADS доступна; полный текст не получен |
| 9 | Rana N., Zhang Y., Kagalwala T., Bailey T. — Leveraging advanced data analytics, machine learning, and metrology models to enable critical dimension metrology solutions for advanced integrated circuit nodes. Journal of Micro/Nanolithography, MEMS, and MOEMS 13(4), 041415, 2014 | 10.1117/1.JMM.13.4.041415 | ML и гибридная CD-метрология; вспомогательное направление, не доказанная декомпозиция дозовой ошибки | Доступны сокращённые аннотационные сведения; полный текст не получен |

## Исследовательский вопрос для прогона

Какие статистические методы в этих работах применяются для разложения разброса критического размера (CD) и дозовой ошибки на источники, связанные с фотошаблоном, экспонированием, последующим процессом и метрологией? Какие входные данные и план эксперимента требуются каждому методу, какие источники он действительно способен различить и какие ограничения имеет? Есть ли в самих работах обоснование объёма выборки или приведены только примеры конкретных экспериментов?

## Что приложить к коллекции

1. К записи Mack et al. 2023 прикрепить PDF конференционной версии 2022 года и в примечании указать: «Related conference version, DOI 10.1117/12.2614445». Не выдавать его за финальный журнальный PDF.
2. Для остальных статей не прикреплять непроверенные копии. Если появится институциональный доступ, скачать PDF с IEEE/SPIE/Elsevier и после этого углубить обзор.
3. Не указывать точные формулы, размеры выборки или численные результаты, которых нет в доступных аннотациях и фрагментах.
