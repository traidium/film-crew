# کارتِ صحنه (Scene Card) — خروجیِ ایجنت ۰۱، ورودیِ همهٔ نقش‌ها

```
SCENE CARD v2
title:
one_visual_idea:        # یک جمله — اجباری
style:                  # از style-registry
genre:
duration_total_s:       # مثلاً 16
shots:                  # تعدادِ شات‌ها و مدتِ هرکدام
tool:                   # Seedance 2.5 / Cinema Studio / ...
aspect_ratio:
audio_mode:             # NO_MUSIC_EXTERNAL_TRACK | DIEGETIC_ONLY | WITH_DIALOGUE | ...
music_track:            # اگر آهنگِ بیرونی هست: bpm، متر، نقاطِ اوج (ثانیه)، یا "unknown"
references:             # هر رفرنس: label (im1…), کار (USE FOR), چه چیز گرفته نمی‌شود
counts:                 # شمارِ قفل‌شده‌ی آدم/ساز/پراپ
hardest_constraint:     # همان که سه بار تکرار می‌شود
narrative_patterns:     # ≤ 3 با شماره + برچسب V/S
prop_ledger:            # کاشت ← برداشت
continuity:             # standalone | extend | continuity-reference | project
```
بدونِ `one_visual_idea` و `audio_mode` کارت قفل نمی‌شود.

# کارتِ شات (Shot Card) — خروجیِ کارگردان بعد از قفل، ورودیِ ۰۷
```
SHOT n | a–b s
shot_type / angle / lens(FOV) / camera_move(متر در کلِ شات + زمانِ شروع/توقف)
who_in_frame / who_NOT_in_frame
first_frame (حالتِ دقیقِ فریمِ اول)
action_with_seconds
end_state (حالتِ فریمِ آخر — در فازِ ریتم، نه الزاماً ساکن)
light (منبع + دما)
sound (لیستِ بسته)
locks (شمارش، هویت، دست‌ها، متن)
```

# Handoff
هر نقش خروجیِ خود را با سرتیترِ `FROM: <نقش> | TO: <نقش> | SCENE: <title>` می‌دهد و فقط فیلدهای مربوطِ خودش را تغییر می‌دهد.
