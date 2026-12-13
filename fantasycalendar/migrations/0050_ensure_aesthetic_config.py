from django.db import migrations


def ensure_aesthetic_config(model, AestheticConfig, populate_default=False):
    if model.aesthetic_config is None:
        if populate_default:
            model.aesthetic_config = AestheticConfig(
                page_header_back_color='#191970',  # midnight blue
                page_header_text_color='#D3D3D3',  # light gray
                page_body_back_color='#D3D3D3',  # light gray
                page_body_header_text_color='#000000',  # black
                page_body_body_text_color='#000000',  # black
                page_body_header_link_color='#191970',  # midnight blue
                page_body_body_link_color='#008B8B',  # dark cyan
                calendar_back_color='#808080',  # gray
                calendar_label_back_color='#99C4D2',  # 153, 196, 210 (~ pale cerulean)
                calendar_label_text_color='#000000',  # black
                calendar_label_link_color='#191970',  # midnight blue
                calendar_item_back_color='#ADD8E6',  # light blue
                calendar_item_header_text_color='#000000',  # black
                calendar_item_body_text_color='#000000',  # black
                calendar_loading_icon_color='#0000FF'  # blue
            )
        else:
            model.aesthetic_config = AestheticConfig()
        model.aesthetic_config.save()
        model.save()

def forwards(apps, _):
    AestheticConfig = apps.get_model('fantasycalendar', 'AestheticConfig')
    World = apps.get_model('fantasycalendar', 'World')
    DisplayConfig = apps.get_model('fantasycalendar', 'DisplayConfig')
    DisplayUnitConfig = apps.get_model('fantasycalendar', 'DisplayUnitConfig')
    worlds = World.objects.all()
    display_configs = DisplayConfig.objects.all()
    display_unit_configs = DisplayUnitConfig.objects.all()
    for world in worlds:
        ensure_aesthetic_config(world, AestheticConfig, populate_default=True)
    for display_config in display_configs:
        ensure_aesthetic_config(display_config, AestheticConfig, populate_default=False)
    for display_unit_config in display_unit_configs:
        ensure_aesthetic_config(display_unit_config, AestheticConfig, populate_default=False)

def backwards(apps, _):
    World = apps.get_model('fantasycalendar', 'World')
    DisplayConfig = apps.get_model('fantasycalendar', 'DisplayConfig')
    DisplayUnitConfig = apps.get_model('fantasycalendar', 'DisplayUnitConfig')
    worlds = World.objects.all()
    display_configs = DisplayConfig.objects.all()
    display_unit_configs = DisplayUnitConfig.objects.all()
    for world in worlds:
        world.aesthetic_config.delete()
    for display_config in display_configs:
        display_config.aesthetic_config.delete()
    for display_unit_config in display_unit_configs:
        display_unit_config.aesthetic_config.delete()


class Migration(migrations.Migration):

    dependencies = [
        ('fantasycalendar', '0049_alter_calendar_default_display_config_and_more'),
    ]

    operations = [
        migrations.RunPython(forwards, backwards)
    ]
