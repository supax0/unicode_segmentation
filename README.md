<div align="center">

<img src="https://raw.githubusercontent.com/sultan-language/sultanc-vscode/main/icons/sultanc-logo.svg" alt="SultanC" width="80">

# تقطيع يونيكود

**حدود المحارف المرئية والكلمات والجمل**

<img src="https://img.shields.io/badge/license-MIT%20and%20Unicode--3.0-blue" alt="MIT and Unicode-3.0">

**العربية** · [English](docs/en/README.md)

</div>

<div dir="rtl">

ما يراه القارئ محرفا واحدا قد يكون عدة نقاط ترميز، كالحرف وحركاته أو الرمز التعبيري المركب. وهذه الحزمة تجد أين ينتهي المحرف المرئي والكلمة والجملة. والبيانات من يونيكود 18.0.

## الميزات

- حدود المحارف المرئية (عناقيد الرسم)
- حدود الكلمات
- حدود الجمل
- المواضع بنقاط الترميز أو بالبايتات
- اجتياز كل حالات ملفات الاختبار الرسمية ليونيكود

## التثبيت

باستعمال [سوباكس](https://github.com/sultan-language/supax)، من دليل المشروع:

<div dir="ltr">

```sh
supax add unicode_segmentation
```

</div>

## الوحدات

| الوحدة | الاسم الإنجليزي | المحتوى |
|---|---|---|
| `تقطيع_يونيكود` | `unicode_segmentation` | كل ما في الحزمة |
| `تقطيع_يونيكود.عناقيد` | `unicode_segmentation.grapheme` | حدود المحارف المرئية |
| `تقطيع_يونيكود.كلمات` | `unicode_segmentation.word` | حدود الكلمات |
| `تقطيع_يونيكود.جمل` | `unicode_segmentation.sentence` | حدود الجمل |

## ملاحظات

- الصفر وطول النص من الحدود دائما، إلا في النص الفارغ.
- تتبع حدود الكلمات القواعد الافتراضية، وهي لا تقسم اللغات التي تكتب بلا مسافات.

## الترخيص

الشيفرة برخصة [MIT](LICENSE)، والجداول وملفات الاختبار من يونيكود برخصة [Unicode-3.0](LICENSE-UNICODE).

</div>
