from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("m3u", "0019_m3uaccountprofile_exp_date"),
    ]

    operations = [
        migrations.AddField(
            model_name="m3uaccount",
            name="stream_output_format",
            field=models.CharField(
                choices=[("ts", "MPEG-TS (.ts)"), ("m3u8", "HLS (.m3u8)")],
                default="ts",
                help_text=(
                    "Extension des URL de flux générées côté provider pour les comptes "
                    "Xtream Codes (XC) : .ts (MPEG-TS) ou .m3u8 (HLS). Appliqué à l'ingest "
                    "(refresh du compte)."
                ),
                max_length=8,
            ),
        ),
    ]
