"""مولّد تلقائياً — مكتبة commonmark لـ APL.

ماركداون CommonMark.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية commonmark، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMONMARK_FUNCS = {
    "كومون_مارك_بلوكس_اطّلع": "commonmark.blocks.peek",
    "كومون_مارك_بلوكس_باراجراف": "commonmark.blocks.Paragraph",
    "كومون_مارك_بلوكس_باراجراف_فيناليز": "commonmark.blocks.Paragraph.finalize",
    "كومون_مارك_بلوكس_باراجراف_كان_يحتوي": "commonmark.blocks.Paragraph.can_contain",
    "كومون_مارك_بلوكس_باراجراف_كونتينوي": "commonmark.blocks.Paragraph.continue_",
    "كومون_مارك_بلوكس_بارس_قائمة_ماركير": "commonmark.blocks.parse_list_marker",
    "كومون_مارك_بلوكس_بارسير": "commonmark.blocks.Parser",
    "كومون_مارك_بلوكس_بارسير_أضف_تشيلد": "commonmark.blocks.Parser.add_child",
    "كومون_مارك_بلوكس_بارسير_أضف_سطر": "commonmark.blocks.Parser.add_line",
    "كومون_مارك_بلوكس_بارسير_أغلق_ونماتشيد_بلوكس": "commonmark.blocks.Parser.close_unmatched_blocks",
    "كومون_مارك_بلوكس_بارسير_ادفانك_التالي_نونسباك": "commonmark.blocks.Parser.advance_next_nonspace",
    "كومون_مارك_بلوكس_بارسير_ادفانك_وفسيت": "commonmark.blocks.Parser.advance_offset",
    "كومون_مارك_بلوكس_بارسير_بارس": "commonmark.blocks.Parser.parse",
    "كومون_مارك_بلوكس_بارسير_بروسيس_ينلينيس": "commonmark.blocks.Parser.process_inlines",
    "كومون_مارك_بلوكس_بارسير_جد_التالي_نونسباك": "commonmark.blocks.Parser.find_next_nonspace",
    "كومون_مارك_بلوكس_بارسير_فيناليز": "commonmark.blocks.Parser.finalize",
    "كومون_مارك_بلوكس_بارسير_ينكوربورات_سطر": "commonmark.blocks.Parser.incorporate_line",
    "كومون_مارك_بلوكس_بلوك": "commonmark.blocks.Block",
    "كومون_مارك_بلوكس_بلوك_ستارتس": "commonmark.blocks.BlockStarts",
    "كومون_مارك_بلوكس_بلوك_ستارتس_اتكس_هيدينج": "commonmark.blocks.BlockStarts.atx_heading",
    "كومون_مارك_بلوكس_بلوك_ستارتس_بلوك_كوت": "commonmark.blocks.BlockStarts.block_quote",
    "كومون_مارك_بلوكس_بلوك_ستارتس_ثيماتيك_بريك": "commonmark.blocks.BlockStarts.thematic_break",
    "كومون_مارك_بلوكس_بلوك_ستارتس_سيتيكست_هيدينج": "commonmark.blocks.BlockStarts.setext_heading",
    "كومون_مارك_بلوكس_بلوك_ستارتس_فينسيد_كود_بلوك": "commonmark.blocks.BlockStarts.fenced_code_block",
    "كومون_مارك_بلوكس_بلوك_ستارتس_قائمة_عنصر": "commonmark.blocks.BlockStarts.list_item",
    "كومون_مارك_بلوكس_بلوك_ستارتس_هتمل_بلوك": "commonmark.blocks.BlockStarts.html_block",
    "كومون_مارك_بلوكس_بلوك_ستارتس_يندينتيد_كود_بلوك": "commonmark.blocks.BlockStarts.indented_code_block",
    "كومون_مارك_بلوكس_بلوك_فيناليز": "commonmark.blocks.Block.finalize",
    "كومون_مارك_بلوكس_بلوك_كان_يحتوي": "commonmark.blocks.Block.can_contain",
    "كومون_مارك_بلوكس_بلوك_كوت": "commonmark.blocks.BlockQuote",
    "كومون_مارك_بلوكس_بلوك_كوت_فيناليز": "commonmark.blocks.BlockQuote.finalize",
    "كومون_مارك_بلوكس_بلوك_كوت_كان_يحتوي": "commonmark.blocks.BlockQuote.can_contain",
    "كومون_مارك_بلوكس_بلوك_كوت_كونتينوي": "commonmark.blocks.BlockQuote.continue_",
    "كومون_مارك_بلوكس_بلوك_كونتينوي": "commonmark.blocks.Block.continue_",
    "كومون_مارك_بلوكس_ثيماتيك_بريك": "commonmark.blocks.ThematicBreak",
    "كومون_مارك_بلوكس_ثيماتيك_بريك_فيناليز": "commonmark.blocks.ThematicBreak.finalize",
    "كومون_مارك_بلوكس_ثيماتيك_بريك_كان_يحتوي": "commonmark.blocks.ThematicBreak.can_contain",
    "كومون_مارك_بلوكس_ثيماتيك_بريك_كونتينوي": "commonmark.blocks.ThematicBreak.continue_",
    "كومون_مارك_بلوكس_دوكومينت": "commonmark.blocks.Document",
    "كومون_مارك_بلوكس_دوكومينت_فيناليز": "commonmark.blocks.Document.finalize",
    "كومون_مارك_بلوكس_دوكومينت_كان_يحتوي": "commonmark.blocks.Document.can_contain",
    "كومون_مارك_بلوكس_دوكومينت_كونتينوي": "commonmark.blocks.Document.continue_",
    "كومون_مارك_بلوكس_عنصر": "commonmark.blocks.Item",
    "كومون_مارك_بلوكس_عنصر_فيناليز": "commonmark.blocks.Item.finalize",
    "كومون_مارك_بلوكس_عنصر_كان_يحتوي": "commonmark.blocks.Item.can_contain",
    "كومون_مارك_بلوكس_عنصر_كونتينوي": "commonmark.blocks.Item.continue_",
    "كومون_مارك_بلوكس_قائمة": "commonmark.blocks.List",
    "كومون_مارك_بلوكس_قائمة_فيناليز": "commonmark.blocks.List.finalize",
    "كومون_مارك_بلوكس_قائمة_كان_يحتوي": "commonmark.blocks.List.can_contain",
    "كومون_مارك_بلوكس_قائمة_كونتينوي": "commonmark.blocks.List.continue_",
    "كومون_مارك_بلوكس_كود_بلوك": "commonmark.blocks.CodeBlock",
    "كومون_مارك_بلوكس_كود_بلوك_فيناليز": "commonmark.blocks.CodeBlock.finalize",
    "كومون_مارك_بلوكس_كود_بلوك_كان_يحتوي": "commonmark.blocks.CodeBlock.can_contain",
    "كومون_مارك_بلوكس_كود_بلوك_كونتينوي": "commonmark.blocks.CodeBlock.continue_",
    "كومون_مارك_بلوكس_ليستس_طابق": "commonmark.blocks.lists_match",
    "كومون_مارك_بلوكس_نهاية_ويث_بلانك_سطر": "commonmark.blocks.ends_with_blank_line",
    "كومون_مارك_بلوكس_هتمل_بلوك": "commonmark.blocks.HtmlBlock",
    "كومون_مارك_بلوكس_هتمل_بلوك_فيناليز": "commonmark.blocks.HtmlBlock.finalize",
    "كومون_مارك_بلوكس_هتمل_بلوك_كان_يحتوي": "commonmark.blocks.HtmlBlock.can_contain",
    "كومون_مارك_بلوكس_هتمل_بلوك_كونتينوي": "commonmark.blocks.HtmlBlock.continue_",
    "كومون_مارك_بلوكس_هل_بلانك": "commonmark.blocks.is_blank",
    "كومون_مارك_بلوكس_هل_سباك_ور_تاب": "commonmark.blocks.is_space_or_tab",
    "كومون_مارك_بلوكس_هيدينج": "commonmark.blocks.Heading",
    "كومون_مارك_بلوكس_هيدينج_فيناليز": "commonmark.blocks.Heading.finalize",
    "كومون_مارك_بلوكس_هيدينج_كان_يحتوي": "commonmark.blocks.Heading.can_contain",
    "كومون_مارك_بلوكس_هيدينج_كونتينوي": "commonmark.blocks.Heading.continue_",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير": "commonmark.render.rst.ReStructuredTextRenderer",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_باراجراف": "commonmark.render.rst.ReStructuredTextRenderer.paragraph",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_بلوك_كوت": "commonmark.render.rst.ReStructuredTextRenderer.block_quote",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_دوكومينت": "commonmark.render.rst.ReStructuredTextRenderer.document",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_سترونج": "commonmark.render.rst.ReStructuredTextRenderer.strong",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_سوفتبريك": "commonmark.render.rst.ReStructuredTextRenderer.softbreak",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_عنصر": "commonmark.render.rst.ReStructuredTextRenderer.item",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_قائمة": "commonmark.render.rst.ReStructuredTextRenderer.list",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كر": "commonmark.render.rst.ReStructuredTextRenderer.cr",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كود": "commonmark.render.rst.ReStructuredTextRenderer.code",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_كود_بلوك": "commonmark.render.rst.ReStructuredTextRenderer.code_block",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_ليت": "commonmark.render.rst.ReStructuredTextRenderer.lit",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_لينك": "commonmark.render.rst.ReStructuredTextRenderer.link",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_لينيبريك": "commonmark.render.rst.ReStructuredTextRenderer.linebreak",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_نص": "commonmark.render.rst.ReStructuredTextRenderer.text",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_هيدينج": "commonmark.render.rst.ReStructuredTextRenderer.heading",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يماج": "commonmark.render.rst.ReStructuredTextRenderer.image",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يمف": "commonmark.render.rst.ReStructuredTextRenderer.emph",
    "كومون_مارك_ريندير_رست_ري_ستروكتوريد_نص_رينديرير_يندينت_أسطر": "commonmark.render.rst.ReStructuredTextRenderer.indent_lines",
    "كومون_مارك_ريندير_رينديرير_رينديرير": "commonmark.render.renderer.Renderer",
    "كومون_مارك_ريندير_رينديرير_رينديرير_اوت": "commonmark.render.renderer.Renderer.out",
    "كومون_مارك_ريندير_رينديرير_رينديرير_ريندير": "commonmark.render.renderer.Renderer.render",
    "كومون_مارك_ريندير_رينديرير_رينديرير_كر": "commonmark.render.renderer.Renderer.cr",
    "كومون_مارك_ريندير_رينديرير_رينديرير_ليت": "commonmark.render.renderer.Renderer.lit",
    "كومون_مارك_ريندير_هتمل_بوتينتيالي_ونساف": "commonmark.render.html.potentially_unsafe",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير": "commonmark.render.html.HtmlRenderer",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_اترس": "commonmark.render.html.HtmlRenderer.attrs",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_اوت": "commonmark.render.html.HtmlRenderer.out",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_باراجراف": "commonmark.render.html.HtmlRenderer.paragraph",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_بلوك_كوت": "commonmark.render.html.HtmlRenderer.block_quote",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_تاج": "commonmark.render.html.HtmlRenderer.tag",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_ثيماتيك_بريك": "commonmark.render.html.HtmlRenderer.thematic_break",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_سترونج": "commonmark.render.html.HtmlRenderer.strong",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_سوفتبريك": "commonmark.render.html.HtmlRenderer.softbreak",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_عنصر": "commonmark.render.html.HtmlRenderer.item",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_قائمة": "commonmark.render.html.HtmlRenderer.list",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كود": "commonmark.render.html.HtmlRenderer.code",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كود_بلوك": "commonmark.render.html.HtmlRenderer.code_block",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كوستوم_بلوك": "commonmark.render.html.HtmlRenderer.custom_block",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_كوستوم_ينلين": "commonmark.render.html.HtmlRenderer.custom_inline",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_لينك": "commonmark.render.html.HtmlRenderer.link",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_لينيبريك": "commonmark.render.html.HtmlRenderer.linebreak",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_نص": "commonmark.render.html.HtmlRenderer.text",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هتمل_بلوك": "commonmark.render.html.HtmlRenderer.html_block",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هتمل_ينلين": "commonmark.render.html.HtmlRenderer.html_inline",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_هيدينج": "commonmark.render.html.HtmlRenderer.heading",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يسكاب": "commonmark.render.html.HtmlRenderer.escape",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يماج": "commonmark.render.html.HtmlRenderer.image",
    "كومون_مارك_ريندير_هتمل_هتمل_رينديرير_يمف": "commonmark.render.html.HtmlRenderer.emph",
    "كومون_مارك_فرّغ_بريبار": "commonmark.dump.prepare",
    "كومون_مارك_فرّغ_فرّغ_AST": "commonmark.dump.dumpAST",
    "كومون_مارك_فرّغ_فرّغ_JSON": "commonmark.dump.dumpJSON",
    "كومون_مارك_كمارك_مين": "commonmark.cmark.main",
    "كومون_مارك_كومون_ريبلاك_ونساف_حرف": "commonmark.common.replace_unsafe_char",
    "كومون_مارك_كومون_نورماليز_وري": "commonmark.common.normalize_uri",
    "كومون_مارك_كومون_ونيسكاب_حرف": "commonmark.common.unescape_char",
    "كومون_مارك_كومون_ونيسكاب_نص": "commonmark.common.unescape_string",
    "كومون_مارك_كومون_يسكاب_كسمل": "commonmark.common.escape_xml",
    "كومون_مارك_مين_كومونمارك": "commonmark.main.commonmark",
    "كومون_مارك_نود_نود": "commonmark.node.Node",
    "كومون_مارك_نود_نود_أدرج_بعد": "commonmark.node.Node.insert_after",
    "كومون_مارك_نود_نود_أدرج_قبل": "commonmark.node.Node.insert_before",
    "كومون_مارك_نود_نود_ألحق_تشيلد": "commonmark.node.Node.append_child",
    "كومون_مارك_نود_نود_بريبيند_تشيلد": "commonmark.node.Node.prepend_child",
    "كومون_مارك_نود_نود_بريتي": "commonmark.node.Node.pretty",
    "كومون_مارك_نود_نود_نورماليز": "commonmark.node.Node.normalize",
    "كومون_مارك_نود_نود_هل_كونتينير": "commonmark.node.Node.is_container",
    "كومون_مارك_نود_نود_والكير": "commonmark.node.Node.walker",
    "كومون_مارك_نود_نود_والكير_2": "commonmark.node.NodeWalker",
    "كومون_مارك_نود_نود_والكير_التالي": "commonmark.node.NodeWalker.next",
    "كومون_مارك_نود_نود_والكير_ريسوم_عند": "commonmark.node.NodeWalker.resume_at",
    "كومون_مارك_نود_نود_والكير_نكست": "commonmark.node.NodeWalker.nxt",
    "كومون_مارك_نود_نود_ونلينك": "commonmark.node.Node.unlink",
    "كومون_مارك_نود_هل_كونتينير": "commonmark.node.is_container",
    "كومون_مارك_نورماليز_ريفيرينك_نورماليز_ريفيرينك": "commonmark.normalize_reference.normalize_reference",
    "كومون_مارك_ينلينيس_سمارت_داشيس": "commonmark.inlines.smart_dashes",
    "كومون_مارك_ينلينيس_نص": "commonmark.inlines.text",
    "كومون_مارك_ينلينيس_ينلين_بارسير": "commonmark.inlines.InlineParser",
    "كومون_مارك_ينلينيس_ينلين_بارسير_أضف_براكيت": "commonmark.inlines.InlineParser.addBracket",
    "كومون_مارك_ينلينيس_ينلين_بارسير_احذف_براكيت": "commonmark.inlines.InlineParser.removeBracket",
    "كومون_مارك_ينلينيس_ينلين_بارسير_احذف_ديليميتير": "commonmark.inlines.InlineParser.removeDelimiter",
    "كومون_مارك_ينلينيس_ينلين_بارسير_احذف_ديليميتيرس_بيتوين": "commonmark.inlines.InlineParser.removeDelimitersBetween",
    "كومون_مارك_ينلينيس_ينلين_بارسير_اطّلع": "commonmark.inlines.InlineParser.peek",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس": "commonmark.inlines.InlineParser.parse",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_أغلق_براكيت": "commonmark.inlines.InlineParser.parseCloseBracket",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_افتح_براكيت": "commonmark.inlines.InlineParser.parseOpenBracket",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_اوتولينك": "commonmark.inlines.InlineParser.parseAutolink",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_باكتيكس": "commonmark.inlines.InlineParser.parseBackticks",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_باكسلاش": "commonmark.inlines.InlineParser.parseBackslash",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_بانج": "commonmark.inlines.InlineParser.parseBang",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ريفيرينك": "commonmark.inlines.InlineParser.parseReference",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_تيتل": "commonmark.inlines.InlineParser.parseLinkTitle",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_ديستيناتيون": "commonmark.inlines.InlineParser.parseLinkDestination",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_لينك_لابيل": "commonmark.inlines.InlineParser.parseLinkLabel",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_نص": "commonmark.inlines.InlineParser.parseString",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_نيولين": "commonmark.inlines.InlineParser.parseNewline",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_هتمل_تاج": "commonmark.inlines.InlineParser.parseHtmlTag",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينتيتي": "commonmark.inlines.InlineParser.parseEntity",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينلين": "commonmark.inlines.InlineParser.parseInline",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بارس_ينلينيس": "commonmark.inlines.InlineParser.parseInlines",
    "كومون_مارك_ينلينيس_ينلين_بارسير_بروسيس_يمفاسيس": "commonmark.inlines.InlineParser.processEmphasis",
    "كومون_مارك_ينلينيس_ينلين_بارسير_سبنل": "commonmark.inlines.InlineParser.spnl",
    "كومون_مارك_ينلينيس_ينلين_بارسير_سكان_ديليمس": "commonmark.inlines.InlineParser.scanDelims",
    "كومون_مارك_ينلينيس_ينلين_بارسير_طابق": "commonmark.inlines.InlineParser.match",
    "كومون_مارك_ينلينيس_ينلين_بارسير_هاندل_ديليم": "commonmark.inlines.InlineParser.handleDelim",
}

COMMONMARK_CONSTS = {
    "كومون_مارك_بلوكس_CODE_يندينت": "commonmark.blocks.CODE_INDENT",
    "كومون_مارك_كومون_CDATA": "commonmark.common.CDATA",
    "كومون_مارك_كومون_اتريبوت": "commonmark.common.ATTRIBUTE",
    "كومون_مارك_كومون_اتريبوتيفالوي": "commonmark.common.ATTRIBUTEVALUE",
    "كومون_مارك_كومون_اتريبوتيفالويسبيك": "commonmark.common.ATTRIBUTEVALUESPEC",
    "كومون_مارك_كومون_اتريبوتينام": "commonmark.common.ATTRIBUTENAME",
    "كومون_مارك_كومون_بروسيسينجينستروكتيون": "commonmark.common.PROCESSINGINSTRUCTION",
    "كومون_مارك_كومون_تاجنام": "commonmark.common.TAGNAME",
    "كومون_مارك_كومون_داوبليكوتيدفالوي": "commonmark.common.DOUBLEQUOTEDVALUE",
    "كومون_مارك_كومون_ديكلاراتيون": "commonmark.common.DECLARATION",
    "كومون_مارك_كومون_سينجليكوتيدفالوي": "commonmark.common.SINGLEQUOTEDVALUE",
    "كومون_مارك_كومون_كسملسبيسيال": "commonmark.common.XMLSPECIAL",
    "كومون_مارك_كومون_كلوسيتاج": "commonmark.common.CLOSETAG",
    "كومون_مارك_كومون_هتملتاج": "commonmark.common.HTMLTAG",
    "كومون_مارك_كومون_هتملكومينت": "commonmark.common.HTMLCOMMENT",
    "كومون_مارك_كومون_وبينتاج": "commonmark.common.OPENTAG",
    "كومون_مارك_كومون_ونكوتيدفالوي": "commonmark.common.UNQUOTEDVALUE",
    "كومون_مارك_كومون_يسكابابل": "commonmark.common.ESCAPABLE",
    "كومون_مارك_كومون_ينتيتي": "commonmark.common.ENTITY",
    "كومون_مارك_ينلينيس_يسكابيد_CHAR": "commonmark.inlines.ESCAPED_CHAR",
}

IMPORT_MODULES = ['commonmark', 'commonmark.blocks', 'commonmark.cmark', 'commonmark.common', 'commonmark.dump', 'commonmark.inlines', 'commonmark.main', 'commonmark.node', 'commonmark.normalize_reference', 'commonmark.render.html', 'commonmark.render.renderer', 'commonmark.render.rst']
IMPORT_CHECK = r"(?<![\w.])(?:commonmark)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMONMARK_HELP = [
    "# commonmark - ماركداون CommonMark",
]

_COMMONMARK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _commonmark_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMONMARK_CONSTS:
        return COMMONMARK_CONSTS[word]
    if word in COMMONMARK_FUNCS:
        return COMMONMARK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMONMARK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMONMARK_TOKEN.sub(_commonmark_replace, text)
