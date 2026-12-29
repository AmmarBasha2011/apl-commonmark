Last updated: 2026-12-01

# مكتبة commonmark للغة APL

ماركداون CommonMark. كلمات عربية للغة APL تلف حزمة Python الحقيقية `commonmark`.

## التثبيت

```
عمار مكتبة تحميل commonmark
```

أو من داخل مشروعك:

```apl
استورد commonmark
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `commonmark`، فلازم تكون متسطبة:

```
pip install commonmark
```

## الكلمات اللي بتضيفها

**191 عنصراً عربياً** (الدوال: 171، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كومون_مارك_بلوكس_اطّلع` | `commonmark.blocks.peek` | دالة |
| `كومون_مارك_بلوكس_باراجراف` | `commonmark.blocks.Paragraph` | دالة |
| `كومون_مارك_بلوكس_باراجراف_فيناليز` | `commonmark.blocks.Paragraph.finalize` | دالة |
| `كومون_مارك_بلوكس_باراجراف_كان_يحتوي` | `commonmark.blocks.Paragraph.can_contain` | دالة |
| `كومون_مارك_بلوكس_باراجراف_كونتينوي` | `commonmark.blocks.Paragraph.continue_` | دالة |
| `كومون_مارك_بلوكس_بارس_قائمة_ماركير` | `commonmark.blocks.parse_list_marker` | دالة |
| `كومون_مارك_بلوكس_بارسير` | `commonmark.blocks.Parser` | دالة |
| `كومون_مارك_بلوكس_بارسير_أضف_تشيلد` | `commonmark.blocks.Parser.add_child` | دالة |
| `كومون_مارك_بلوكس_بارسير_أضف_سطر` | `commonmark.blocks.Parser.add_line` | دالة |
| `كومون_مارك_بلوكس_بارسير_أغلق_ونماتشيد_بلوكس` | `commonmark.blocks.Parser.close_unmatched_blocks` | دالة |
| `كومون_مارك_بلوكس_بارسير_ادفانك_التالي_نونسباك` | `commonmark.blocks.Parser.advance_next_nonspace` | دالة |
| `كومون_مارك_بلوكس_بارسير_ادفانك_وفسيت` | `commonmark.blocks.Parser.advance_offset` | دالة |
| `كومون_مارك_بلوكس_بارسير_بارس` | `commonmark.blocks.Parser.parse` | دالة |
| `كومون_مارك_بلوكس_بارسير_بروسيس_ينلينيس` | `commonmark.blocks.Parser.process_inlines` | دالة |
| `كومون_مارك_بلوكس_بارسير_جد_التالي_نونسباك` | `commonmark.blocks.Parser.find_next_nonspace` | دالة |
| `كومون_مارك_بلوكس_بارسير_فيناليز` | `commonmark.blocks.Parser.finalize` | دالة |
| `كومون_مارك_بلوكس_بارسير_ينكوربورات_سطر` | `commonmark.blocks.Parser.incorporate_line` | دالة |
| `كومون_مارك_بلوكس_بلوك` | `commonmark.blocks.Block` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس` | `commonmark.blocks.BlockStarts` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_اتكس_هيدينج` | `commonmark.blocks.BlockStarts.atx_heading` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_بلوك_كوت` | `commonmark.blocks.BlockStarts.block_quote` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_ثيماتيك_بريك` | `commonmark.blocks.BlockStarts.thematic_break` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_سيتيكست_هيدينج` | `commonmark.blocks.BlockStarts.setext_heading` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_فينسيد_كود_بلوك` | `commonmark.blocks.BlockStarts.fenced_code_block` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_قائمة_عنصر` | `commonmark.blocks.BlockStarts.list_item` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_هتمل_بلوك` | `commonmark.blocks.BlockStarts.html_block` | دالة |
| `كومون_مارك_بلوكس_بلوك_ستارتس_يندينتيد_كود_بلوك` | `commonmark.blocks.BlockStarts.indented_code_block` | دالة |
| `كومون_مارك_بلوكس_بلوك_فيناليز` | `commonmark.blocks.Block.finalize` | دالة |
| `كومون_مارك_بلوكس_بلوك_كان_يحتوي` | `commonmark.blocks.Block.can_contain` | دالة |
| `كومون_مارك_بلوكس_بلوك_كوت` | `commonmark.blocks.BlockQuote` | دالة |
| `كومون_مارك_بلوكس_بلوك_كوت_فيناليز` | `commonmark.blocks.BlockQuote.finalize` | دالة |
| `كومون_مارك_بلوكس_بلوك_كوت_كان_يحتوي` | `commonmark.blocks.BlockQuote.can_contain` | دالة |
| `كومون_مارك_بلوكس_بلوك_كوت_كونتينوي` | `commonmark.blocks.BlockQuote.continue_` | دالة |
| `كومون_مارك_بلوكس_بلوك_كونتينوي` | `commonmark.blocks.Block.continue_` | دالة |
| `كومون_مارك_بلوكس_ثيماتيك_بريك` | `commonmark.blocks.ThematicBreak` | دالة |
| `كومون_مارك_بلوكس_ثيماتيك_بريك_فيناليز` | `commonmark.blocks.ThematicBreak.finalize` | دالة |
| `كومون_مارك_بلوكس_ثيماتيك_بريك_كان_يحتوي` | `commonmark.blocks.ThematicBreak.can_contain` | دالة |
| `كومون_مارك_بلوكس_ثيماتيك_بريك_كونتينوي` | `commonmark.blocks.ThematicBreak.continue_` | دالة |
| `كومون_مارك_بلوكس_دوكومينت` | `commonmark.blocks.Document` | دالة |
| `كومون_مارك_بلوكس_دوكومينت_فيناليز` | `commonmark.blocks.Document.finalize` | دالة |
| `كومون_مارك_بلوكس_دوكومينت_كان_يحتوي` | `commonmark.blocks.Document.can_contain` | دالة |
| `كومون_مارك_بلوكس_دوكومينت_كونتينوي` | `commonmark.blocks.Document.continue_` | دالة |
| `كومون_مارك_بلوكس_عنصر` | `commonmark.blocks.Item` | دالة |
| `كومون_مارك_بلوكس_عنصر_فيناليز` | `commonmark.blocks.Item.finalize` | دالة |
| `كومون_مارك_بلوكس_عنصر_كان_يحتوي` | `commonmark.blocks.Item.can_contain` | دالة |
| `كومون_مارك_بلوكس_عنصر_كونتينوي` | `commonmark.blocks.Item.continue_` | دالة |
| `كومون_مارك_بلوكس_قائمة` | `commonmark.blocks.List` | دالة |
| `كومون_مارك_بلوكس_قائمة_فيناليز` | `commonmark.blocks.List.finalize` | دالة |
| `كومون_مارك_بلوكس_قائمة_كان_يحتوي` | `commonmark.blocks.List.can_contain` | دالة |
| `كومون_مارك_بلوكس_قائمة_كونتينوي` | `commonmark.blocks.List.continue_` | دالة |
| `كومون_مارك_بلوكس_كود_بلوك` | `commonmark.blocks.CodeBlock` | دالة |
| `كومون_مارك_بلوكس_كود_بلوك_فيناليز` | `commonmark.blocks.CodeBlock.finalize` | دالة |
| `كومون_مارك_بلوكس_كود_بلوك_كان_يحتوي` | `commonmark.blocks.CodeBlock.can_contain` | دالة |
| `كومون_مارك_بلوكس_كود_بلوك_كونتينوي` | `commonmark.blocks.CodeBlock.continue_` | دالة |
| `كومون_مارك_بلوكس_ليستس_طابق` | `commonmark.blocks.lists_match` | دالة |
| `كومون_مارك_بلوكس_نهاية_ويث_بلانك_سطر` | `commonmark.blocks.ends_with_blank_line` | دالة |
| `كومون_مارك_بلوكس_هتمل_بلوك` | `commonmark.blocks.HtmlBlock` | دالة |
| `كومون_مارك_بلوكس_هتمل_بلوك_فيناليز` | `commonmark.blocks.HtmlBlock.finalize` | دالة |
| `كومون_مارك_بلوكس_هتمل_بلوك_كان_يحتوي` | `commonmark.blocks.HtmlBlock.can_contain` | دالة |
| `كومون_مارك_بلوكس_هتمل_بلوك_كونتينوي` | `commonmark.blocks.HtmlBlock.continue_` | دالة |
| `كومون_مارك_بلوكس_هل_بلانك` | `commonmark.blocks.is_blank` | دالة |
| `كومون_مارك_بلوكس_هل_سباك_ور_تاب` | `commonmark.blocks.is_space_or_tab` | دالة |
| `كومون_مارك_بلوكس_هيدينج` | `commonmark.blocks.Heading` | دالة |
| `كومون_مارك_بلوكس_هيدينج_فيناليز` | `commonmark.blocks.Heading.finalize` | دالة |
| `كومون_مارك_بلوكس_هيدينج_كان_يحتوي` | `commonmark.blocks.Heading.can_contain` | دالة |
| `كومون_مارك_بلوكس_هيدينج_كونتينوي` | `commonmark.blocks.Heading.continue_` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير` | `commonmark.render.rst.ReStructuredTextRenderer` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_باراجراف` | `commonmark.render.rst.ReStructuredTextRenderer.paragraph` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_بلوك_كوت` | `commonmark.render.rst.ReStructuredTextRenderer.block_quote` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_دوكومينت` | `commonmark.render.rst.ReStructuredTextRenderer.document` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_سترونج` | `commonmark.render.rst.ReStructuredTextRenderer.strong` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_سوفتبريك` | `commonmark.render.rst.ReStructuredTextRenderer.softbreak` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_عنصر` | `commonmark.render.rst.ReStructuredTextRenderer.item` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_قائمة` | `commonmark.render.rst.ReStructuredTextRenderer.list` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كر` | `commonmark.render.rst.ReStructuredTextRenderer.cr` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كود` | `commonmark.render.rst.ReStructuredTextRenderer.code` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كود_بلوك` | `commonmark.render.rst.ReStructuredTextRenderer.code_block` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_ليت` | `commonmark.render.rst.ReStructuredTextRenderer.lit` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_لينك` | `commonmark.render.rst.ReStructuredTextRenderer.link` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_لينيبريك` | `commonmark.render.rst.ReStructuredTextRenderer.linebreak` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_نص` | `commonmark.render.rst.ReStructuredTextRenderer.text` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_هيدينج` | `commonmark.render.rst.ReStructuredTextRenderer.heading` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يماج` | `commonmark.render.rst.ReStructuredTextRenderer.image` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يمف` | `commonmark.render.rst.ReStructuredTextRenderer.emph` | دالة |
| `كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يندينت_أسطر` | `commonmark.render.rst.ReStructuredTextRenderer.indent_lines` | دالة |
| `كومون_مارك_ريندير_رينديرير_رينديرير` | `commonmark.render.renderer.Renderer` | دالة |
| `كومون_مارك_ريندير_رينديرير_رينديرير_اوت` | `commonmark.render.renderer.Renderer.out` | دالة |
| `كومون_مارك_ريندير_رينديرير_رينديرير_ريندير` | `commonmark.render.renderer.Renderer.render` | دالة |
| `كومون_مارك_ريندير_رينديرير_رينديرير_كر` | `commonmark.render.renderer.Renderer.cr` | دالة |
| `كومون_مارك_ريندير_رينديرير_رينديرير_ليت` | `commonmark.render.renderer.Renderer.lit` | دالة |
| `كومون_مارك_ريندير_هتمل_بوتينتيالي_ونساف` | `commonmark.render.html.potentially_unsafe` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير` | `commonmark.render.html.HtmlRenderer` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_اترس` | `commonmark.render.html.HtmlRenderer.attrs` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_اوت` | `commonmark.render.html.HtmlRenderer.out` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_باراجراف` | `commonmark.render.html.HtmlRenderer.paragraph` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_بلوك_كوت` | `commonmark.render.html.HtmlRenderer.block_quote` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_تاج` | `commonmark.render.html.HtmlRenderer.tag` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_ثيماتيك_بريك` | `commonmark.render.html.HtmlRenderer.thematic_break` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_سترونج` | `commonmark.render.html.HtmlRenderer.strong` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_سوفتبريك` | `commonmark.render.html.HtmlRenderer.softbreak` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_عنصر` | `commonmark.render.html.HtmlRenderer.item` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_قائمة` | `commonmark.render.html.HtmlRenderer.list` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كود` | `commonmark.render.html.HtmlRenderer.code` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كود_بلوك` | `commonmark.render.html.HtmlRenderer.code_block` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كوستوم_بلوك` | `commonmark.render.html.HtmlRenderer.custom_block` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كوستوم_ينلين` | `commonmark.render.html.HtmlRenderer.custom_inline` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_لينك` | `commonmark.render.html.HtmlRenderer.link` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_لينيبريك` | `commonmark.render.html.HtmlRenderer.linebreak` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_نص` | `commonmark.render.html.HtmlRenderer.text` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هتمل_بلوك` | `commonmark.render.html.HtmlRenderer.html_block` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هتمل_ينلين` | `commonmark.render.html.HtmlRenderer.html_inline` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هيدينج` | `commonmark.render.html.HtmlRenderer.heading` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يسكاب` | `commonmark.render.html.HtmlRenderer.escape` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يماج` | `commonmark.render.html.HtmlRenderer.image` | دالة |
| `كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يمف` | `commonmark.render.html.HtmlRenderer.emph` | دالة |
| `كومون_مارك_فرّغ_بريبار` | `commonmark.dump.prepare` | دالة |
| `كومون_مارك_فرّغ_فرّغ_AST` | `commonmark.dump.dumpAST` | دالة |
| `كومون_مارك_فرّغ_فرّغ_JSON` | `commonmark.dump.dumpJSON` | دالة |
| `كومون_مارك_كمارك_مين` | `commonmark.cmark.main` | دالة |
| `كومون_مارك_كومون_ريبلاك_ونساف_حرف` | `commonmark.common.replace_unsafe_char` | دالة |
| `كومون_مارك_كومون_نورماليز_وري` | `commonmark.common.normalize_uri` | دالة |
| `كومون_مارك_كومون_ونيسكاب_حرف` | `commonmark.common.unescape_char` | دالة |
| `كومون_مارك_كومون_ونيسكاب_نص` | `commonmark.common.unescape_string` | دالة |
| `كومون_مارك_كومون_يسكاب_كسمل` | `commonmark.common.escape_xml` | دالة |
| `كومون_مارك_مين_كومونمارك` | `commonmark.main.commonmark` | دالة |
| `كومون_مارك_نود_نود` | `commonmark.node.Node` | دالة |
| `كومون_مارك_نود_نود_أدرج_بعد` | `commonmark.node.Node.insert_after` | دالة |
| `كومون_مارك_نود_نود_أدرج_قبل` | `commonmark.node.Node.insert_before` | دالة |
| `كومون_مارك_نود_نود_ألحق_تشيلد` | `commonmark.node.Node.append_child` | دالة |
| `كومون_مارك_نود_نود_بريبيند_تشيلد` | `commonmark.node.Node.prepend_child` | دالة |
| `كومون_مارك_نود_نود_بريتي` | `commonmark.node.Node.pretty` | دالة |
| `كومون_مارك_نود_نود_نورماليز` | `commonmark.node.Node.normalize` | دالة |
| `كومون_مارك_نود_نود_هل_كونتينير` | `commonmark.node.Node.is_container` | دالة |
| `كومون_مارك_نود_نود_والكير` | `commonmark.node.Node.walker` | دالة |
| `كومون_مارك_نود_نود_والكير_2` | `commonmark.node.NodeWalker` | دالة |
| `كومون_مارك_نود_نود_والكير_التالي` | `commonmark.node.NodeWalker.next` | دالة |
| `كومون_مارك_نود_نود_والكير_ريسوم_عند` | `commonmark.node.NodeWalker.resume_at` | دالة |
| `كومون_مارك_نود_نود_والكير_نكست` | `commonmark.node.NodeWalker.nxt` | دالة |
| `كومون_مارك_نود_نود_ونلينك` | `commonmark.node.Node.unlink` | دالة |
| `كومون_مارك_نود_هل_كونتينير` | `commonmark.node.is_container` | دالة |
| `كومون_مارك_نورماليز_ريفيرينك_نورماليز_ريفيرينك` | `commonmark.normalize_reference.normalize_reference` | دالة |
| `كومون_مارك_ينلينيس_سمارت_داشيس` | `commonmark.inlines.smart_dashes` | دالة |
| `كومون_مارك_ينلينيس_نص` | `commonmark.inlines.text` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير` | `commonmark.inlines.InlineParser` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_أضف_براكيت` | `commonmark.inlines.InlineParser.addBracket` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_احذف_براكيت` | `commonmark.inlines.InlineParser.removeBracket` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_احذف_ديليميتير` | `commonmark.inlines.InlineParser.removeDelimiter` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_احذف_ديليميتيرس_بيتوين` | `commonmark.inlines.InlineParser.removeDelimitersBetween` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_اطّلع` | `commonmark.inlines.InlineParser.peek` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس` | `commonmark.inlines.InlineParser.parse` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_أغلق_براكيت` | `commonmark.inlines.InlineParser.parseCloseBracket` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_افتح_براكيت` | `commonmark.inlines.InlineParser.parseOpenBracket` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_اوتولينك` | `commonmark.inlines.InlineParser.parseAutolink` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_باكتيكس` | `commonmark.inlines.InlineParser.parseBackticks` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_باكسلاش` | `commonmark.inlines.InlineParser.parseBackslash` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_بانج` | `commonmark.inlines.InlineParser.parseBang` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ريفيرينك` | `commonmark.inlines.InlineParser.parseReference` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_تيتل` | `commonmark.inlines.InlineParser.parseLinkTitle` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_ديستيناتيون` | `commonmark.inlines.InlineParser.parseLinkDestination` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_لابيل` | `commonmark.inlines.InlineParser.parseLinkLabel` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_نص` | `commonmark.inlines.InlineParser.parseString` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_نيولين` | `commonmark.inlines.InlineParser.parseNewline` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_هتمل_تاج` | `commonmark.inlines.InlineParser.parseHtmlTag` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينتيتي` | `commonmark.inlines.InlineParser.parseEntity` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينلين` | `commonmark.inlines.InlineParser.parseInline` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينلينيس` | `commonmark.inlines.InlineParser.parseInlines` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_بروسيس_يمفاسيس` | `commonmark.inlines.InlineParser.processEmphasis` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_سبنل` | `commonmark.inlines.InlineParser.spnl` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_سكان_ديليمس` | `commonmark.inlines.InlineParser.scanDelims` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_طابق` | `commonmark.inlines.InlineParser.match` | دالة |
| `كومون_مارك_ينلينيس_ينلين_بارسير_هاندل_ديليم` | `commonmark.inlines.InlineParser.handleDelim` | دالة |
| `كومون_مارك_بلوكس_CODE_يندينت` | `commonmark.blocks.CODE_INDENT` | ثابت |
| `كومون_مارك_كومون_CDATA` | `commonmark.common.CDATA` | ثابت |
| `كومون_مارك_كومون_اتريبوت` | `commonmark.common.ATTRIBUTE` | ثابت |
| `كومون_مارك_كومون_اتريبوتيفالوي` | `commonmark.common.ATTRIBUTEVALUE` | ثابت |
| `كومون_مارك_كومون_اتريبوتيفالويسبيك` | `commonmark.common.ATTRIBUTEVALUESPEC` | ثابت |
| `كومون_مارك_كومون_اتريبوتينام` | `commonmark.common.ATTRIBUTENAME` | ثابت |
| `كومون_مارك_كومون_بروسيسينجينستروكتيون` | `commonmark.common.PROCESSINGINSTRUCTION` | ثابت |
| `كومون_مارك_كومون_تاجنام` | `commonmark.common.TAGNAME` | ثابت |
| `كومون_مارك_كومون_داوبليكوتيدفالوي` | `commonmark.common.DOUBLEQUOTEDVALUE` | ثابت |
| `كومون_مارك_كومون_ديكلاراتيون` | `commonmark.common.DECLARATION` | ثابت |
| `كومون_مارك_كومون_سينجليكوتيدفالوي` | `commonmark.common.SINGLEQUOTEDVALUE` | ثابت |
| `كومون_مارك_كومون_كسملسبيسيال` | `commonmark.common.XMLSPECIAL` | ثابت |
| `كومون_مارك_كومون_كلوسيتاج` | `commonmark.common.CLOSETAG` | ثابت |
| `كومون_مارك_كومون_هتملتاج` | `commonmark.common.HTMLTAG` | ثابت |
| `كومون_مارك_كومون_هتملكومينت` | `commonmark.common.HTMLCOMMENT` | ثابت |
| `كومون_مارك_كومون_وبينتاج` | `commonmark.common.OPENTAG` | ثابت |
| `كومون_مارك_كومون_ونكوتيدفالوي` | `commonmark.common.UNQUOTEDVALUE` | ثابت |
| `كومون_مارك_كومون_يسكابابل` | `commonmark.common.ESCAPABLE` | ثابت |
| `كومون_مارك_كومون_ينتيتي` | `commonmark.common.ENTITY` | ثابت |
| `كومون_مارك_ينلينيس_يسكابيد_CHAR` | `commonmark.inlines.ESCAPED_CHAR` | ثابت |
