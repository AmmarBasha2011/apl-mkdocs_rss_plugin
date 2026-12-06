"""مولّد تلقائياً — مكتبة mkdocs_rss_plugin لـ APL.

مكتبة mkdocs_rss_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_rss_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_RSS_PLUGIN_FUNCS = {
    "مكدوكس_رس_بلوجين_إعداد_رس_بلوجين_إعداد": "mkdocs_rss_plugin.config.RssPluginConfig",
    "مكدوكس_رس_بلوجين_بلوجين_جيت_رس_بلوجين": "mkdocs_rss_plugin.plugin.GitRssPlugin",
    "مكدوكس_رس_بلوجين_بلوجين_جيت_رس_بلوجين_عند_إعداد": "mkdocs_rss_plugin.plugin.GitRssPlugin.on_config",
    "مكدوكس_رس_بلوجين_بلوجين_جيت_رس_بلوجين_عند_باج_كونتينت": "mkdocs_rss_plugin.plugin.GitRssPlugin.on_page_content",
    "مكدوكس_رس_بلوجين_بلوجين_جيت_رس_بلوجين_عند_بوست_بويلد": "mkdocs_rss_plugin.plugin.GitRssPlugin.on_post_build",
    "مكدوكس_رس_بلوجين_بلوجين_جيت_رس_بلوجين_عند_ستارتوب": "mkdocs_rss_plugin.plugin.GitRssPlugin.on_startup",
    "مكدوكس_رس_بلوجين_تيميزونير_ضبط_تاريخ_ووقت_زونينفو": "mkdocs_rss_plugin.timezoner.set_datetime_zoneinfo",
    "مكدوكس_رس_بلوجين_جيت_ماناجير_سي_سي_هاندلير": "mkdocs_rss_plugin.git_manager.ci.CiHandler",
    "مكدوكس_رس_بلوجين_جيت_ماناجير_سي_سي_هاندلير_ريس_سي_وارنينجس": "mkdocs_rss_plugin.git_manager.ci.CiHandler.raise_ci_warnings",
    "مكدوكس_رس_بلوجين_جيت_ماناجير_سي_سي_هاندلير_كوميت_عدد": "mkdocs_rss_plugin.git_manager.ci.CiHandler.commit_count",
    "مكدوكس_رس_بلوجين_جيت_ماناجير_سي_سي_هاندلير_هل_شالو_كلون": "mkdocs_rss_plugin.git_manager.ci.CiHandler.is_shallow_clone",
    "مكدوكس_رس_بلوجين_موديلس_باج_ينفورماتيون": "mkdocs_rss_plugin.models.PageInformation",
    "مكدوكس_رس_بلوجين_موديلس_رس_فيد_أساس": "mkdocs_rss_plugin.models.RssFeedBase",
    "مكدوكس_رس_بلوجين_موديلس_مكدوكس_باج_سوبسيت": "mkdocs_rss_plugin.models.MkdocsPageSubset",
    "مكدوكس_رس_بلوجين_موديلس_مكدوكس_باج_سوبسيت_فروم_باج": "mkdocs_rss_plugin.models.MkdocsPageSubset.from_page",
    "مكدوكس_رس_بلوجين_وتيل_وتيل": "mkdocs_rss_plugin.util.Util",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_بويلد_ورل": "mkdocs_rss_plugin.util.Util.build_url",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_اوثورس_فروم_ميتا": "mkdocs_rss_plugin.util.Util.get_authors_from_meta",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_تاريخ_فروم_ميتا": "mkdocs_rss_plugin.util.Util.get_date_from_meta",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_ديسكريبتيون_ور_مجرد": "mkdocs_rss_plugin.util.Util.get_description_or_abstract",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_ريموت_يماج_طول": "mkdocs_rss_plugin.util.Util.get_remote_image_length",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_سيت_ورل": "mkdocs_rss_plugin.util.Util.get_site_url",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_قيمة_فروم_دوت_مفتاح": "mkdocs_rss_plugin.util.Util.get_value_from_dot_key",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_كاتيجوريس_فروم_ميتا": "mkdocs_rss_plugin.util.Util.get_categories_from_meta",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_لوكال_يماج_طول": "mkdocs_rss_plugin.util.Util.get_local_image_length",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_ملف_داتيس": "mkdocs_rss_plugin.util.Util.get_file_dates",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جلب_يماج": "mkdocs_rss_plugin.util.Util.get_image",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_جويس_لغة": "mkdocs_rss_plugin.util.Util.guess_locale",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_حمّل_يماجيس_فور_باجيس": "mkdocs_rss_plugin.util.Util.load_images_for_pages",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_صفّي_باجيس": "mkdocs_rss_plugin.util.Util.filter_pages",
    "مكدوكس_رس_بلوجين_وتيل_وتيل_فيد_إلى_جسون": "mkdocs_rss_plugin.util.Util.feed_to_json",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_أساس_ينتيجراتيون_ماتيريال_ثيم_أساس": "mkdocs_rss_plugin.integrations.theme_material_base.IntegrationMaterialThemeBase",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_أساس_ينتيجراتيون_ماتيريال_ثيم_أساس_هل_مكدوكس_ثيم_ماتيريال": "mkdocs_rss_plugin.integrations.theme_material_base.IntegrationMaterialThemeBase.is_mkdocs_theme_material",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج_اوثور_اسم_فروم_يد": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog.author_name_from_id",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج_هل_باج_ا_بلوج_بوست": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog.is_page_a_blog_post",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج_هل_بلوج_بلوجين_ينابليد_مكدوكس": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog.is_blog_plugin_enabled_mkdocs",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كارد_بويلد_مسار_فور_باج": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_card_build_path_for_page",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كارد_ذاكرة_مؤقتة_مسار_فور_باج": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_card_cache_path_for_page",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كارد_ورل_فور_باج": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_card_url_for_page",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كاردس_بويلد_دير": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_cards_build_dir",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كاردس_دير": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_cards_dir",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_جلب_سوسيال_كاردس_ذاكرة_مؤقتة_دير": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.get_social_cards_cache_dir",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_حمّل_ذاكرة_مؤقتة_كاردس_مانيفيست": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.load_cache_cards_manifest",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_هل_سوسيال_بلوجين_اند_كاردس_ينابليد_مكدوكس": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.is_social_plugin_and_cards_enabled_mkdocs",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_هل_سوسيال_بلوجين_ينابليد_باج": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.is_social_plugin_enabled_page",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_هل_سوسيال_بلوجين_ينابليد_مكدوكس": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.is_social_plugin_enabled_mkdocs",
}

MKDOCS_RSS_PLUGIN_CONSTS = {
    "مكدوكس_رس_بلوجين_بلوجين_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.plugin.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_تيميزونير_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.timezoner.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_جيت_ماناجير_سي_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.git_manager.ci.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_كونستانتس_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.constants.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_موديلس_TYPE_تشيكينج": "mkdocs_rss_plugin.models.TYPE_CHECKING",
    "مكدوكس_رس_بلوجين_وتيل_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.util.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_أساس_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.integrations.theme_material_base.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_أساس_ينتيجراتيون_ماتيريال_ثيم_أساس_IS_THEME_ماتيريال": "mkdocs_rss_plugin.integrations.theme_material_base.IntegrationMaterialThemeBase.IS_THEME_MATERIAL",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_أساس_ينتيجراتيون_ماتيريال_ثيم_أساس_THEME_NAME": "mkdocs_rss_plugin.integrations.theme_material_base.IntegrationMaterialThemeBase.THEME_NAME",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج_IS_BLOG_بلوجين_ينابليد": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog.IS_BLOG_PLUGIN_ENABLED",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_بلوج_بلوجين_ينتيجراتيون_ماتيريال_بلوج_IS_ينابليد": "mkdocs_rss_plugin.integrations.theme_material_blog_plugin.IntegrationMaterialBlog.IS_ENABLED",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_مكدوكس_لوجير_NAME": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.MKDOCS_LOGGER_NAME",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_IS_سوسيال_بلوجين_CARDS_ينابليد": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.IS_SOCIAL_PLUGIN_CARDS_ENABLED",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_IS_سوسيال_بلوجين_ينابليد": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.IS_SOCIAL_PLUGIN_ENABLED",
    "مكدوكس_رس_بلوجين_ينتيجراتيونس_ثيم_ماتيريال_سوسيال_بلوجين_ينتيجراتيون_ماتيريال_سوسيال_كاردس_IS_ينابليد": "mkdocs_rss_plugin.integrations.theme_material_social_plugin.IntegrationMaterialSocialCards.IS_ENABLED",
}

IMPORT_MODULES = ['mkdocs_rss_plugin', 'mkdocs_rss_plugin.config', 'mkdocs_rss_plugin.constants', 'mkdocs_rss_plugin.git_manager.ci', 'mkdocs_rss_plugin.integrations.theme_material_base', 'mkdocs_rss_plugin.integrations.theme_material_blog_plugin', 'mkdocs_rss_plugin.integrations.theme_material_social_plugin', 'mkdocs_rss_plugin.models', 'mkdocs_rss_plugin.plugin', 'mkdocs_rss_plugin.timezoner', 'mkdocs_rss_plugin.util']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_rss_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_RSS_PLUGIN_HELP = [
    "# mkdocs_rss_plugin - مكتبة mkdocs_rss_plugin للغة APL",
]

_MKDOCS_RSS_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_rss_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_RSS_PLUGIN_CONSTS:
        return MKDOCS_RSS_PLUGIN_CONSTS[word]
    if word in MKDOCS_RSS_PLUGIN_FUNCS:
        return MKDOCS_RSS_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_RSS_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_RSS_PLUGIN_TOKEN.sub(_mkdocs_rss_plugin_replace, text)
