from tutor import hooks
from tutormfe.hooks import PLUGIN_SLOTS

# Custom brand package with orange theme
hooks.Filters.ENV_PATCHES.add_item(
    (
        "mfe-dockerfile-post-npm-install",
        """
RUN npm install '@edx/brand@git+https://github.com/rtkuc1/learnpa-brand-openedx.git#main'
""",
    )
)

# Hide the default footer across all MFEs (both possible widget IDs)
PLUGIN_SLOTS.add_items([
    (
        "all",
        "footer_slot",
        """
        {
          op: PLUGIN_OPERATIONS.Hide,
          widgetId: 'default_contents',
        }"""
    ),
    (
        "all",
        "footer_slot",
        """
        {
          op: PLUGIN_OPERATIONS.Hide,
          widgetId: 'custom_footer',
        }"""
    ),
])
