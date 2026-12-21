# Qanat Keys

[Татарча](README.tt-Cyrl.md) · [Tatarça](README.tt-Latn.md) · [Русский](README.ru.md) · [English](README.md)

<p align="center"><img src="assets/qanat-banner.png" alt="Qanat Keys — Tatar keyboard layouts for Windows" width="100%"></p>

**Tatar xärefläre — AltGr aşa.** Windows öçen ike klaviatura cäyelmäse.

*Qanat* — «qanat». Künegelgän klaviaturağa tatar xäreflären östägez.

## Cäyelmäne saylaw

| Paket | Nigez | Östämä xäreflär | Windows tele |
| --- | --- | --- | --- |
| **TatAltGr** | Rusça ЙЦУКЕН | ә ө ү җ ң һ | Tatar tele |
| **LatAltGr** | İnglizçä US QWERTY | ä ö ü ç ş ğ ñ ı İ | İngliz tele (AQŞ) |

Bersen genä dä, ikesen dä urnaştırırğa mömkin. **AltGr — uñ yaqtağı Alt töymäse**. Xäref şunda uq yazıla, östämä töymägä basarğa kiräkmi.

## Töymälär sxeması

Aq bilgelär — US/rus klaviaturasındağı ğädäti bilgelär; zäñgärsu xäreflär — tatar kirillitsası, altınsu xäreflär — tatar latinitsası. Sxemada Caps Lock sünderelgändäge **Shift + AltGr** qatlamı kürsätelgän.

![Qanat Keys — Shift + AltGr](assets/keymap.svg)

AltGr belän Shift + AltGr arasında küçü öçen [HTML añlatmasın](docs/keymap.html) sanaqta açığız. GitHub README eçendä SVG räsemen kürsätä, HTML biten eşlätmi.

## Tatar kirillitsası · TatAltGr

| Töymä | AltGr | Shift + AltGr |
| :---: | :---: | :---: |
| У / E | ү | Ү |
| Н / Y | ң | Ң |
| Х / [ | һ | Һ |
| А / F | ә | Ә |
| О / J | ө | Ө |
| Ж / ; | җ | Җ |

## Tatar latinitsası · LatAltGr

Ğädäti US QWERTY häm Shift belän yazu saqlana. AltGr aşa tatar xärefläre genä östälä.

| US töymäse | AltGr | Shift + AltGr |
| :---: | :---: | :---: |
| A | ä | Ä |
| O | ö | Ö |
| U | ü | Ü |
| C | ç | Ç |
| S | ş | Ş |
| G | ğ | Ğ |
| N | ñ | Ñ |
| I | ı | İ |

**I töymäse:** ğädi basu — **i**, Shift belän — **I**, AltGr belän — **ı**, Shift + AltGr belän — **İ**. Latin yazmasında **i/İ** — noqtalı, **ı/I** — noqtasız par. AltGr aşa ğädäti US QWERTY'da bulmağan ike xäref kertelä. **ı** häm **İ** üzara keçkenä häm baş xäref parı tügel. Tablitsa Caps Lock sünderelgän oçraq öçen birelgän.

## Urnaştıru

1. Kiräkle arxivnı yökläp alığız: [TatAltGr-windows.zip](dist/TatAltGr-windows.zip) · [LatAltGr-windows.zip](dist/LatAltGr-windows.zip).
2. **ZIP arxivın tulısınça açığız.** `setup.exe`, MSI faylları häm arxitektura papkaları bergä qalsın.
3. `TatAltGr` yäki `LatAltGr` papkasındağı `setup.exe` faylın eşlätegez. Windows sorasa, administrator röxsäten raslağız.
4. **Yaña cäyelmäne saylağançı Windows'nı yañadan qabızığız.** İke paketnı da urnaştırsağız, ikesennän soñ ber tapqır yañadan qabızu citä.
5. Cäyelmäne **Win + Space** aşa saylağız. İsemlektä bulmasa, Windows tel köyläwlärendä tieşle telneñ klaviaturaların tikşeregez: **Settings → Time & language → Language & region → Language options → Keyboards**. Bülek isemnäre Windows telenä häm versiäsenä bäyle.

Bloknotta tikşeregez: TatAltGr **AltGr + F → ә**; LatAltGr **AltGr + A → ä**, **AltGr + I → ı**, **Shift + AltGr + I → İ**.

## Yañartu häm beterü

Şul uq cäyelmäneñ yaña versiäsen urnaştırğançı, iske paketnı Windows quşımtalar isemlegennän beteregez häm sanaqnı yañadan qabızığız. Yaña paketnı urnaştırğaç, tağın yañadan qabızığız. TatAltGr häm LatAltGr — ayırım paketlar, alarnı bergä qullanırğa mömkin. Cäyelmäne bötenläy beterü öçen paketnı häm tel köyläwlärendäge qalğan klaviatura yazmasın beteregez, annan soñ sanaqnı yañadan qabızığız.

## Yaraşlılıq

- MKLC paketlarında x86, x64, iske IA-64 häm WOW64 öçen DLL faylları bar. Ayırım ARM64 cıyılması yuq; ARM64 tikşerelmägän.
- Programma Unicode belän eşlärgä tieş. İske programmalarda qayber xäreflär döres kürenmäskä mömkin. Quşımtalar AltGr töymä quşılmaların üzläre öçen dä qullana ala.
- Latin cäyelmäse tekstnı avtomatik küçermi häm räsmi imla standartı bilgelämi.

## Çığanaqlar

[KLC faylları](src) · [Cıyu häm tikşerü](docs/BUILD.md) · [Üzgäreşlär](CHANGELOG.md).

## Litsenziä

Cäyelmälärneñ çığanaqları, qorallar häm dokumentlar — **[MIT](LICENSE)**. Microsoft urnaştıru komponentları häm birelgän banner bu litsenziägä kermi: [östämä iskärmälär](THIRD_PARTY_NOTICES.md).
