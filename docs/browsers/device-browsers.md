# Embedded & Device Browsers

[Smart TV](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Smart+TV) · [Automotive](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Automotive) · [Gaming Consoles](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Gaming+Consoles) · [VR / AR Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=VR+%2F+AR+Browsers) · [E-Reader Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=E-Reader+Browsers) · [Smart Display Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Smart+Display+Browsers) · [Single-Board Computer Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Single-Board+Computer+Browsers) · [Handheld Device Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Handheld+Device+Browsers) · [Microcontroller Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Microcontroller+Browsers) · [Kiosk Browsers](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Kiosk+Browsers) · [Embedded Runtimes](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Embedded+Runtimes) · [Compare four TV browsers](https://browsers.osintech.dev/#compare?ids=samsung-tv-browser,lg-web-browser,amazon-silk-tv,odin-vidaa)

Record the model, region and software version before comparing behavior. A built-in browser is part of the device software described by its manufacturer. A platform app has a manufacturer listing, which does not guarantee installation on every device. An installable browser has a separate package. A web runtime may have no user interface.

Use the device family, integration and platform filters together. An unverified field stays empty in exports. A platform engine table alone cannot identify the runtime inside a particular application.

## Platform versions

[Compare TV engines by year](https://browsers.osintech.dev/#ecosystem?view=tv) · [Download the version table](https://browsers.osintech.dev/downloads/tv-engines.json) · [Compare Android TV apps](https://browsers.osintech.dev/#compare?ids=tv-bro,jiosphere-tv,hibrowser-tv)

Samsung dates its platform by TV model year. LG distinguishes the browser from web apps on early webOS TV releases. On webOS TV 1.x and 2.x, web apps used WebKit while the browser used Chromium 26 and 34 respectively. A major version alone cannot establish security patch status.

## Samsung Browser for TV

Samsung lists a large-screen browser under Internet. Its TV edition has a separate application ID.

**Device family** · Samsung Smart TV · Platform app

[Source 1](https://www.samsung.com/us/tvs/smart-tv/samsung-tv-apps-detail/?appId=3202010022079) · [Source 2](https://developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html)

## LG Web Browser

Open web addresses from Home and manage visit history on supported LG TVs.

**Device family** · LG webOS TV · Built-in

[Source 1](https://eguide.lgappstv.com/manual/w20_mr10/atsc/Contents/useful/webbrowser_k_u_b/enga/w50__useful__webbrowser_k_u_b__enga.html) · [Source 2](https://webostv.developer.lge.com/develop/specifications/web-api-and-web-engine)

## Amazon Silk for Fire TV

Silk supports bookmarks and private browsing on Fire TV. Amazon WebView has a separate role in hybrid apps.

**Device family** · Fire TV devices · Platform app

[Source 1](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html) · [Source 2](https://developer.amazon.com/docs/fire-tv/web-hybrid-app-faq)

## Odin Browser

Hisense lists Odin in the Australian U6SAU specification. Confirm the browser separately on other models.

**Device family** · Hisense U6SAU · Built-in

[Source 1](https://dtc-aus-api.hisense.com/medias/100U6SAU-Spec.pdf?context=bWFzdGVyfG1hbnVhbHw2MDkyNHxhcHBsaWNhdGlvbi9wZGZ8YURWaUwyZzFOUzg0T1RBNE1qa3hOekF5T0RFMEx6RXdNRlUyVTBGVkxWTndaV011Y0dSbXwwNGE3ODZkNmRlMjdiYmU1YmNkOTA0MTVhMWVkM2EwNTcxYTQyN2FhYjY2ODFkYzkwYmU3YjlhMGIyZWEzY2I5#page=1) · [Source 2](https://www.vidaa.com/)

## TV Bro

TV Bro supports remote navigation and tabs. Project releases distinguish WebView and GeckoView builds.

**Device family** · Android TV devices · Installable

[Source 1](https://play.google.com/store/apps/details?id=com.phlox.tvwebbrowser&hl=en) · [Source 2](https://github.com/truefedex/tv-bro) · [Source 3](https://github.com/truefedex/tv-bro/releases)

## JioSphere for TV

JioSphere, formerly JioPages, offers voice search and remote navigation on Android TV.

**Device family** · Android TV devices · Installable

[Source 1](https://play.google.com/store/apps/details?id=com.jio.web.androidtv&hl=en)

## HiBrowser

Hisense lists HiBrowser for Android TV and Google TV. Its package name alone cannot establish equivalence with Odin on VIDAA.

**Device family** · Android TV and Google TV devices · Installable

[Source 1](https://play.google.com/store/apps/details?id=com.hisense.odinbrowser&hl=en)

## Automotive browsers

[Compare Chrome and Vivaldi](https://browsers.osintech.dev/#compare?ids=chrome-automotive,vivaldi-automotive) on Polestar 2. These profiles cover apps installed on the car. Android Auto phone projection has a separate compatibility model. Check the model year, market, display and software version before relying on a feature. Use the browser only while safely parked.

Google requires a car profile lock for sign-in, history sync and autofill. Polestar describes optional Vivaldi account sync and restrictions on downloads. Check both browser and vehicle profiles before returning a shared car. The sources do not establish complete erasure.

## Chrome for cars

Chrome runs on compatible cars with Google built-in. Polestar announced a Polestar 2 beta in 2024.

**Device family** · Polestar 2 · Installable

Polestar describes browsing while parked. The announcement covers the initial beta.

[Source 1](https://support.google.com/chrome/answer/14444697?hl=en) · [Source 2](https://www.polestar.com/en-ca/news/what-polestar-did-at-ces-2024/) · [Source 3](https://blog.google/products-and-platforms/platforms/android/android-auto-new-features-ces24/) · [Source 4](https://developer.android.com/training/cars/parked)

## Vivaldi Automotive

Vivaldi offers an in-car edition through Google Play. Polestar documents download restrictions for Polestar 2.

**Device family** · Polestar 2 · Installable

Browsing is available only while parked. Vivaldi says audio may continue when driving starts.

[Source 1](https://help.vivaldi.com/android/android-install/vivaldi-in-android-automotive-os/) · [Source 2](https://investors.polestar.com/news-releases/news-release-details/polestar-brings-vivaldi-web-browser-polestar-2) · [Source 3](https://play.google.com/store/apps/details?id=com.vivaldi.browser.automotive&hl=en)

## Manufacturer browsers

[Compare the three manufacturer profiles](https://browsers.osintech.dev/#compare?ids=tesla-model-3-browser,mbux-eqb-browser,bmw-connecteddrive-internet). The manuals describe available controls. They do not establish the result of a forensic examination after clearing data.

The EQB manual documents a browser under Apps. Mercedes-Benz separately listed [Vivaldi for the E-Class All-Terrain](https://media.mercedes-benz.com/en/press-kit/0eb92a2b-c8bf-44c7-8297-6a5195a8f7ac/article/41ae02c9-5ed4-4990-a2e4-a0371f54434f). That announcement does not identify the EQB browser or its engine.

## Tesla Web Browser

The US Model 3 manual describes clearing browser data and controlling browser audio after minimizing the window.

**Device family** · Tesla Model 3 · Built-in

The manual describes background audio. Page access while moving remains unverified. Use only while parked.

[Source 1](https://www.tesla.com/ownersmanual/model3/en_us/GUID-94B0E05E-F642-4C8E-8FED-E5EB45FA27DA.html) · [Source 2](https://www.tesla.com/ownersmanual/model3/en_us/GUID-7A85FB6B-9DF6-4C55-A2F9-793207E48E9D.html)

## Mercedes-Benz MBUX Browser

The Canadian EQB manual describes tabs, bookmarks and a reading mode. Availability varies by country.

**Device family** · Mercedes-Benz EQB (X243) · Built-in

The August 2023 EQB manual says web pages cannot be displayed while driving.

[Source 1](https://static.oneweb.mercedes-benz.com/css-oom-assets/en-ca/pdf/mercedes-eqb-suv-2023-august-x243-mbux-operators-manual-2.pdf#page=434) · [Source 2](https://static.oneweb.mercedes-benz.com/css-oom-assets/en-ca/pdf/mercedes-eqb-suv-2023-august-x243-mbux-operators-manual-2.pdf#page=435)

## BMW ConnectedDrive Internet (2008)

BMW described web addresses and favorites on the central display for selected German 1, 3 and 7 Series cars in 2008.

**Device family** · BMW 1, 3 and 7 Series (2008) · Built-in

Historical evidence covers the center display. Check the specific vehicle manual for restrictions. Use only while parked.

[Source 1](https://www.press.bmwgroup.com/global/article/attachment/T0012238EN/29191#page=17) · [Source 2](https://www.press.bmwgroup.com/global/article/attachment/T0012238EN/29191#page=18)

## Gaming consoles

[Home consoles](https://browsers.osintech.dev/#catalog?consoleType=Home+console) · [Handhelds](https://browsers.osintech.dev/#catalog?consoleType=Handheld) · [Compare PlayStation browsers](https://browsers.osintech.dev/#compare?ids=ps3-browser,ps4-browser,psp-browser,vita-browser) · [Compare Xbox editions](https://browsers.osintech.dev/#compare?ids=edge-xbox,ie-xbox-360)

Check the generation before using a shortcut or clearing data. Dedicated browsers allow navigation to web addresses. A help viewer or account sign-in page alone does not establish general browsing support. Sony's [PS5 launch FAQ](https://blog.playstation.com/2020/11/09/ps5-the-ultimate-faq/) explicitly excluded a dedicated browser app at launch.

Historical profiles preserve manual and launch evidence. A storefront closure alone cannot establish the behavior of an installed copy.

## PlayStation 4 Internet Browser

Launch Internet Browser from the content area. Use the controller to search, enter addresses and switch windows.

**Device family** · PlayStation 4 · Home console

[Source 1](https://manuals.playstation.net/document/en/ps4/browser/browse.html) · [Source 2](https://manuals.playstation.net/document/en/ps4/browser/bookmark.html)

## PlayStation 3 Internet Browser

The PS3 guide distinguishes window and browse modes. START opens the address keyboard.

**Device family** · PlayStation 3 · Home console

[Source 1](https://manuals.playstation.net/document/en/ps3/current/browser/browser.html) · [Source 2](https://manuals.playstation.net/document/en/ps3/current/network/index.html)

## PSP Internet Browser

The handheld browser includes tabs and a history menu. Sony excludes the Network category on PSP-E1000.

**Device family** · PlayStation Portable · Handheld

[Source 1](https://manuals.playstation.net/document/en/psp/current/network/browser/index.html) · [Source 2](https://manuals.playstation.net/document/en/psp/current/network/index.html) · [Source 3](https://manuals.playstation.net/document/en/psp/current/network/browser/menu.html)

## PlayStation Vita Browser

The Vita guide documents bookmarks, browsing history and optional rear touch pad control.

**Device family** · PlayStation Vita · Handheld

[Source 1](https://manuals.playstation.net/document/en/psvita/browser/) · [Source 2](https://manuals.playstation.net/document/en/psvita/browser/websettings.html)

## Microsoft Edge for Xbox

The September 2021 Xbox update added mouse support and the ability to send a tab to another signed-in device.

**Device family** · Xbox · Home console

[Source 1](https://news.xbox.com/en-us/2021/09/23/september-2021-xbox-update/)

## Internet Explorer for Xbox 360

Xbox Wire described pinning web pages to the dashboard or web hub in the 2012 release.

**Device family** · Xbox 360 · Home console

[Source 1](https://news.xbox.com/en-us/2012/10/22/new-xbox-entertainment-experiences-launching-this-week-across-your-favorite-devices/) · [Source 2](https://news.microsoft.com/en-hk/2012/06/05/20120605/)

## Nintendo browser generations

[Compare handheld editions](https://browsers.osintech.dev/#compare?ids=nintendo-ds-browser,nintendo-dsi-browser,nintendo-3ds-browser,new-nintendo-3ds-browser) · [Compare Wii and Wii U](https://browsers.osintech.dev/#compare?ids=wii-internet-channel,wii-u-browser)

The DS cartridge requires a matching memory expansion. DSi has a separate browser. Nintendo published different specifications for the original 3DS and New 3DS families, even though they share a browser icon. The version and user-agent notes below describe Japanese documentation. They are not measurements of current devices.

| Hardware | Documented browser technology | Important distinction |
| --- | --- | --- |
| [DS and DS Lite](https://www.nintendo.co.jp/ds/browser/spec/index.html) | Opera 8.5 | Cartridge and model-specific expansion |
| [DSi](https://www.nintendo.co.jp/ds/dsiware/hngj/spec.html) | Opera 9.5 | DSi software |
| [Wii](https://www.nintendo.co.jp/wii/features/internet/spec.html) | Opera 9.3 | Internet Channel |
| [3DS family](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/browser.html) | NetFront Browser | Original 3DS and 2DS |
| [New 3DS family](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/modal_net.html) | NetFront Browser NX v3.0 | Separate browser specification |
| [Wii U](https://www.nintendo.co.jp/hardware/wiiu/internetbrowser/browser/index.html) | NetFront Browser NX v3.0 | GamePad and TV |

[Nintendo's Switch support page](https://www.nintendo.com/ph/support/qa/detail/34190) rules out a general Internet browser on Switch. This guide does not count network login screens as browsers.

## Nintendo DS Browser

DS and DS Lite use a browser cartridge and a matching Memory Expansion Pak in the Game Boy Advance slot.

**Device family** · Nintendo DS and DS Lite · Handheld

[Source 1](https://www.nintendo.com/en-gb/Games/Nintendo-DS/Nintendo-DS-Browser-272068.html) · [Source 2](https://www.nintendo.co.jp/ds/browser/spec/index.html)

## Nintendo DSi Browser

The dual-screen DSi browser shipped on some units and was offered through the DSi Shop. New downloads ended in 2017.

**Device family** · Nintendo DSi · Handheld

[Source 1](https://www.nintendo.co.jp/ds/dsiware/hngj/index.html) · [Source 2](https://www.nintendo.co.jp/ds/dsiware/hngj/spec.html) · [Source 3](https://www.nintendo.com/en-gb/Games/Nintendo-DSiWare/Nintendo-DSi-Browser-264501.html) · [Source 4](https://www.nintendo.com/en-gb/News/2017/March/Reminder-regarding-the-Nintendo-DSi-Shop-closure-1209171.html)

## Wii Internet Channel

The Internet Channel brought Opera to Wii. Nintendo says the channel can no longer be downloaded from the Wii Shop.

**Device family** · Wii · Home console

[Source 1](https://www.nintendo.co.jp/wii/features/internet/spec.html) · [Source 2](https://www.nintendo.com/en-gb/Wii/Wii-Channels/Internet-Channel/Internet-Channel-631781.html) · [Source 3](https://en-americas-support.nintendo.com/app/answers/detail/a_id/2669/p/50/c/950) · [Source 4](https://en-americas-support.nintendo.com/app/answers/detail/a_id/27560)

## Nintendo 3DS Internet Browser

The original 3DS and 2DS family uses NetFront Browser. Nintendo documents stylus navigation and image handling.

**Device family** · Nintendo 3DS, 3DS LL and 2DS · Handheld

[Source 1](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/browser.html) · [Source 2](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/index.html) · [Source 3](https://en-americas-support.nintendo.com/app/answers/detail/a_id/503)

## New Nintendo 3DS Internet Browser

Nintendo documents a separate NX browser for New 3DS hardware. Requesting the mobile site changes the user-agent string.

**Device family** · New Nintendo 3DS, New 3DS LL and New 2DS LL · Handheld

[Source 1](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/modal_net.html) · [Source 2](https://www.nintendo.co.jp/hardware/3dsseries/internetbrowser/index.html)

## Wii U Internet Browser

The Wii U browser supports tabs and GamePad navigation. Nintendo documents partial Web Storage support.

**Device family** · Wii U · Home console

[Source 1](https://www.nintendo.co.jp/hardware/wiiu/internetbrowser/browser/index.html) · [Source 2](https://www.nintendo.co.jp/hardware/wiiu/internetbrowser/index.html) · [Source 3](https://en-americas-support.nintendo.com/app/answers/detail/a_id/1484)

## VR / AR Browsers

[Compare Firefox Reality and Wolvic](https://browsers.osintech.dev/#compare?ids=firefox-reality,wolvic)

[Compare Quest, Vision Pro and HoloLens 2](https://browsers.osintech.dev/#compare?ids=meta-quest-browser,safari-visionos,edge-hololens)

Check the headset and package together. For example, the Wolvic download table lists both engines for Quest 3 and a Chromium package for Magic Leap 2. A working page in a floating window tells you little about immersive rendering, hand input or camera permissions.

### Firefox Reality

Mozilla published this VR browser for headsets including Oculus Go. Igalia continued its codebase in Wolvic. The Oculus Go guide describes pointing and clicking with a controller to open VR experiences.

[Source 1](https://blog.mozilla.org/en/mozilla/news/update-on-firefox-reality/) · [Source 2](https://blog.mozilla.org/en/firefox/firefox-reality-oculus-go-vr/) · [Source 3](https://github.com/MozillaReality/FirefoxReality)

### Wolvic

Wolvic offers separate Gecko and Chromium packages. The download page excludes mainland China for the listed Huawei builds. Igalia documents AR support in the Chromium edition.

[Source 1](https://wolvic.com/en/) · [Source 2](https://www.wolvic.com/dl/) · [Source 3](https://www.wolvic.com/en/faq/) · [Source 4](https://github.com/Igalia/wolvic)

### Meta Quest Browser

Open Browser from Apps in Navigator. Meta documents multiple windows, tabs and bookmarks. Check WebXR features at runtime before offering immersive sessions. The browser identifier alone cannot confirm support.

[Source 1](https://www.meta.com/experiences/browser/1916519981771802/) · [Source 2](https://developers.meta.com/vr/documentation/web/browser-specs/) · [Source 3](https://developers.meta.com/vr/documentation/web/webxr-overview/) · [Source 4](https://www.meta.com/en-gb/help/quest/1095931284237787/)

Meta’s [sharing settings](https://www.meta.com/en-gb/help/quest/1095931284237787/) describe usage statistics and crash reports as enabled by default. Turning off Analytics also affects apps using Browser. Device-level collection has separate controls.

### Safari for Apple Vision Pro

Safari 18 on visionOS 2 introduced immersive VR sessions in the browser. WebXR immersive-vr supports transient-pointer input. Look at a target and pinch to select it.

[Source 1](https://support.apple.com/guide/apple-vision-pro/browse-the-web-tan714802d1a/visionos) · [Source 2](https://webkit.org/blog/15865/webkit-features-in-safari-18-0/)

### Microsoft Edge for HoloLens 2

Windows Holographic 21H1 introduced Chromium-based Edge on HoloLens 2. First launch imports legacy Edge settings and data. Microsoft documents the WebXR AR module from Edge 91 and hand input from Edge 93. Microsoft has discontinued WebXR support in Windows Mixed Reality.

[Source 1](https://learn.microsoft.com/en-us/hololens/hololens-new-edge) · [Source 2](https://learn.microsoft.com/en-us/windows/mixed-reality/develop/javascript/webxr-overview)

## E-Reader Browsers

[Compare Kindle and Kobo](https://browsers.osintech.dev/#compare?ids=kindle-paperwhite-browser,kobo-web-browser) · [Compare Sony, PocketBook and BOOX](https://browsers.osintech.dev/#compare?ids=sony-reader-browser,pocketbook-browser,boox-neobrowser)

These profiles cover browsing websites on an e-reader. Kindle for Web runs in a separate browser on another device. A beta label alone tells you nothing about the rendering engine. Check the model and firmware before relying on a particular feature.

### Kindle Paperwhite Experimental Browser

Open Experimental Browser from the Home menu. Amazon’s guide requires Wi-Fi for most sites and describes bookmarks and separate history and cookie controls. Article Mode puts the text in a single column and removes surrounding images and ads.

[Source 1](https://kindle.s3.amazonaws.com/UserGuide/Paperwhite/Kindle_Paperwhite_User_Guide_enUS.pdf)

### Kobo Web Browser

Kobo lists the web browser under Beta Features. Check the availability table for the exact reader model. In Settings, open Beta Features and select Start under Web Browser. Kobo suggests this route to view Wi-Fi hotspot terms.

[Model table](https://help.kobo.com/hc/en-us/articles/360017763733-About-Beta-Features) · [Hotspot instructions](https://help.kobo.com/hc/en-us/articles/360017637213-Add-a-captive-Wi-Fi-hotspot-network-to-your-Kobo-eReader)

### Sony Reader Browser (PRS-T2)

Open Browser from Applications to visit websites and download files or images. The guide lists Auto-fit Pages as enabled by default. Double-tap to fit a page to the window or pinch to adjust zoom.

[Source 1](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/07/02/01/01.html) · [Source 2](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/07/02/02/02.html) · [Source 3](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/07/02/07/07.html) · [Source 4](https://helpguide.sony.net/gbmig/44458041/v1/eng/contents/02/01/01/01.html)

### PocketBook Browser (Verse Pro)

The Verse Pro manual describes favorites, downloads, browsing history and settings to clear cookies and history. Scroll vertically with the hardware buttons or a finger. Pinch to zoom and use the browser menu to rotate the screen.

[Source 1](https://support.pocketbook-int.com/fw/634/u/6.9.850/manual/User_Manual_Verse_Pro_EN.pdf)

### BOOX NeoBrowser

NeoBrowser provides full-screen reading and adjustable font size on BOOX E Ink displays. Long-press a word and select Dictionary to look it up in the built-in dictionary app.

[Source 1](https://help.boox.com/653d4/914cc/5040c)

## Smart Display Browsers

[Compare Echo Show browsers](https://browsers.osintech.dev/#compare?ids=amazon-silk-echo-show,firefox-echo-show)

[Compare Assistant, Family Hub and StanbyME](https://browsers.osintech.dev/#compare?ids=assistant-display-web,family-hub-internet,stanbyme-browser) · [Compare Echo Show and Duo Max](https://browsers.osintech.dev/#compare?ids=amazon-silk-echo-show,yandex-station-duo-max)

Record the device, region and active browser before comparing results. A saved default may now open a different product. The Echo Show example below illustrates why a historical setting cannot identify the browser serving a page today.

### Amazon Silk for Echo Show

Silk supports web searches and bookmarks for both sites and searches on Echo Show. Amazon identifies Chromium as the upstream project. Say “Alexa, open Silk” to launch the browser and browse websites.

[Source 1](https://docs.aws.amazon.com/silk/latest/developerguide/what-is-silk.html#silk-echo-show) · [Source 2](https://digprjsurvey.amazon.com/csad/help/node/200775270)

Amazon’s [Silk FAQ](https://digprjsurvey.amazon.com/csad/help/node/200775270) describes local history and diagnostic reports that may include URLs or recent browsing history. These disclosures cover Silk across devices. The effect of switching household profiles on Echo Show remains unverified.

### Firefox for Echo Show

Firefox could be set as the default browser on Echo Show. Mozilla ended support on April 30, 2021. Devices with Firefox set as the default redirect browsing requests to Amazon Silk.

[Source 1](https://support.mozilla.org/en-US/kb/end-support-firefox-amazon-devices) · [Source 2](https://github.com/mozilla-mobile/firefox-echo-show)

### Google Assistant Smart Display Web Access

Assistant can show web results or open a website directly. Google documents different defaults depending on SafeSearch support. Check Websites in Digital Wellbeing. Web access defaults to allowed with SafeSearch and blocked without it. Supervised accounts and filters can restrict access.

[Source 1](https://support.google.com/assistant/answer/11067831?hl=en)

### Samsung Family Hub Internet

Samsung lists Internet alongside other Family Hub apps. Its US feature page documents search and saved bookmarks. The US listing requires Wi-Fi and a Samsung account. Check the installed app list on your refrigerator.

[Source 1](https://www.samsung.com/us/explore/family-hub-refrigerator/features/)

### LG StanbyME Web Browser

LG lists a full web browser for this movable webOS display. The specification covers model 27ART10AKPL. LG explicitly excludes China from the full browser listing. Other models need separate confirmation.

[Source 1](https://www.lg.com/ph/lifestyle-screens/stanbyme/27art10akpl/)

### Yandex Station Duo Max

The built-in Yandex Browser accepts a URL, site name or search query. Save frequently visited pages as tiles on the browser home screen. Tap the home screen and select Browser. A child profile can restrict access to the app.

[Source 1](https://alice.yandex.ru/support/ru/station/browser-duo-max) · [Source 2](https://nic.yandex.com/contact/)

## Single-Board Computer Browsers

[Compare Raspberry Pi browsers](https://browsers.osintech.dev/#compare?ids=chromium-raspberry-pi,firefox-raspberry-pi,epiphany-raspbian)

[Compare Armbian packages](https://browsers.osintech.dev/#compare?ids=chromium-armbian,firefox-esr-armbian,epiphany-armbian) · [Compare DietPi options](https://browsers.osintech.dev/#compare?ids=chromium-dietpi,firefox-dietpi)

On a freshly installed board, record the image date and edition before checking the browser version. The [OS edition table](https://www.raspberrypi.com/documentation/computers/os.html) lists both browsers for Full. Lite has no graphical desktop. The [release announcement](https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/) describes downloading a selected browser during setup or when first opening a URL. Check the actual image before assuming both browsers are present.

Engine, runtime, repository and license describe the upstream project. A distribution can patch the browser or use different release settings.

### Chromium on Raspberry Pi OS

Chromium is a desktop browser choice on Raspberry Pi OS. The Full edition lists both Chromium and Firefox. Choose Chromium during setup. If no browser was installed, opening a URL can trigger the installer.

[Source 1](https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/) · [Source 2](https://www.raspberrypi.com/documentation/computers/configuration.html) · [Source 3](https://www.raspberrypi.com/documentation/computers/os.html)

### Firefox on Raspberry Pi OS

The Bookworm release introduced an officially supported Firefox build optimized for Raspberry Pi. Select Firefox during desktop setup. The default browser can be changed later in raspi-config.

[Source 1](https://www.raspberrypi.com/news/bookworm-the-new-version-of-raspberry-pi-os/) · [Source 2](https://www.raspberrypi.com/documentation/computers/configuration.html) · [Source 3](https://www.raspberrypi.com/documentation/computers/os.html) · [Source 4](https://www.raspberrypi.com/news/a-new-approach-to-raspberry-pi-os-releases/)

### Epiphany on Raspbian

Collabora adapted GNOME Web for Raspberry Pi. The 2014 release replaced Midori as the planned default. Raspbian offered epiphany-browser via APT. The 2016 PIXEL image retained it alongside Chromium.

[Source 1](https://www.raspberrypi.com/news/web-browser-released/) · [Source 2](https://www.raspberrypi.com/news/introducing-pixel/)

### Which browser should I expect?

The [Armbian desktop installer](https://docs.armbian.com/config/desktops/) chooses the browser by base system and architecture. Its Minimal desktop omits the browser. [DietPi](https://dietpi.com/docs/software/desktop/) gives the user a separate choice. These are installer rules. Board pages establish hardware examples only. We have not inspected the packages on individual devices.

| Setup | Browser selection | Example board |
| --- | --- | --- |
| Armbian Debian on ARM, Mid or Full | `chromium` | Radxa ROCK 5B |
| Armbian Debian on riscv64, Mid or Full | `firefox-esr` | StarFive VisionFive 2 |
| Armbian Ubuntu, Mid or Full | `epiphany-browser` | Orange Pi 5 |
| DietPi desktop | Chromium, Firefox or neither | ODROID-N2 |

Hardkernel marks the [4 GB ODROID-N2](https://www.hardkernel.com/shop/odroid-n2-with-4gbyte-ram/) as discontinued. [DietPi still lists an image](https://dietpi.com/docs/hardware/) for the N2 family. Hardware sales and software availability have separate lifecycles.

A board can run more than one OS. For instance, the [Orange Pi 5 downloads](https://armbian.com/boards/orangepi5) include both Ubuntu and Debian options. Record the base distribution before attributing a browser to this board.

### Chromium on Armbian Debian

Armbian selects Chromium on Debian ARM desktops at the Mid and Full tiers. ROCK 5B is one example of a supported board. Select Mid or Full to include chromium. Minimal omits the browser. Debian riscv64 has a different selection.

[Package](https://packages.debian.org/trixie/chromium) · [Installer rules](https://docs.armbian.com/config/desktops/) · [Source 2](https://armbian.com/boards/rock-5b) · [Source 3](https://docs.radxa.com/en/rock5/rock5b/getting-started/introduction)

### Firefox ESR on Armbian Debian

Armbian selects Firefox ESR for Debian riscv64 desktops. The VisionFive 2 page lists a minimal command-line image. The desktop installer selects firefox-esr at Mid and Full on riscv64. The minimal board image does not include a desktop.

[Package](https://packages.debian.org/trixie/firefox-esr) · [Installer rules](https://docs.armbian.com/config/desktops/) · [Source 2](https://armbian.com/boards/visionfive2) · [Source 3](https://www.starfivetech.com/en/index.php?c=show&id=14&s=hardware)

### GNOME Web on Armbian Ubuntu

Armbian uses GNOME Web (Epiphany) for its Ubuntu desktop installer. Check the base OS when choosing an Orange Pi 5 image. The Mid and Full desktop tiers install epiphany-browser. The Minimal desktop omits it.

[Package](https://packages.ubuntu.com/resolute/epiphany-browser) · [Installer rules](https://docs.armbian.com/config/desktops/) · [Source 2](https://armbian.com/boards/orangepi5)

### Chromium on DietPi

DietPi offers Chromium separately from desktop installation. A dedicated kiosk startup is an additional configuration choice. Select Chromium in DietPi software options. Desktop installation also allows Firefox or no browser.

[Source 1](https://dietpi.com/docs/software/desktop/#chromium) · [Source 2](https://dietpi.com/docs/hardware/) · [Source 3](https://www.hardkernel.com/shop/odroid-n2-with-4gbyte-ram/)

### Firefox on DietPi

Firefox is an optional DietPi desktop browser. DietPi lists ODROID-N2 among supported boards. Choose Firefox during desktop installation. A desktop alone does not imply that Firefox is present.

[Source 1](https://dietpi.com/docs/software/desktop/#firefox) · [Source 2](https://dietpi.com/docs/hardware/) · [Source 3](https://www.hardkernel.com/shop/odroid-n2-with-4gbyte-ram/)

## Handheld Device Browsers

[Compare Steam Deck browsers](https://browsers.osintech.dev/#compare?ids=firefox-steam-deck,chrome-steam-deck,edge-steam-deck) · [Handheld consoles](https://browsers.osintech.dev/#catalog?group=device-browsers&category=Gaming+Consoles&consoleType=Handheld)

[Compare Android enterprise browsers](https://browsers.osintech.dev/#compare?ids=zebra-enterprise-browser,datalogic-enterprise-browser,honeywell-enterprise-browser) · [Velocity web sessions](https://browsers.osintech.dev/#resource/ivanti-velocity-web)

A Steam library shortcut can launch an independently installed package. Record the SteamOS and client versions, package source and launch mode separately. These profiles cover desktop browser packages. The Steam overlay and the integrated browsers on PSP, Vita and Nintendo handhelds have different scopes.

### Firefox on Steam Deck

Valve moved Firefox from the OS repository to Flatpak in SteamOS 3.3. Discover handles updates for that package. In the August 2022 release, opening Firefox on the desktop for the first time prompted installation through Discover.

[Source 1](https://store.steampowered.com/news/posts/?enddate=1659486521&feed=steam_community_announcements)

### Google Chrome on Steam Deck

Valve documented a Chrome installation fix in its March 2022 client update and a Flatpak shutdown fix in August. The March notes describe installation from the non-Steam section of the Library. Check newer clients separately.

[Source 1](https://store.steampowered.com/news/posts/?enddate=1648691448&feed=steam_community_announcements) · [Source 2](https://store.steampowered.com/news/posts/?enddate=1659486521&feed=steam_community_announcements)

### Microsoft Edge on Steam Deck

Microsoft describes a community-maintained Edge Flatpak. Microsoft does not officially support Edge on SteamOS. Open Discover in Desktop Mode and select Edge under Web Browsers. A Steam shortcut can launch the installed package.

[Source 1](https://support.microsoft.com/en-us/edge/xbox-cloud-gaming-in-microsoft-edge-with-steam-deck) · [Source 2](https://github.com/flathub/com.microsoft.Edge)

### Android terminals

Start with the task the operator performs. Datalogic documents which sites an operator can visit. Honeywell can present a choice of application portals. Zebra exposes scanning and printing to web applications. Velocity can also open terminal sessions, so record the session type before comparing it with a browser.

For a repeatable comparison record the device model, Android build, browser package, configured start page and scanner integration. An application returning to its start page does not establish that a previous user's cookies were cleared.

### Zebra Enterprise Browser

Zebra Enterprise Browser exposes scanners and printers to web applications. The 4.0 guide lists supported devices by Android release. Launch a configured web app on the handheld. Its JavaScript can interact with the scanner through Zebra APIs.

[Source 1](https://techdocs.zebra.com/enterprise-browser/4-0/guide/about/) · [Source 2](https://techdocs.zebra.com/enterprise-browser/4-0/guide/setup/) · [Source 3](https://techdocs.zebra.com/enterprise-browser/4-0/guide/compliance/) · [Source 4](https://play.google.com/store/apps/details?id=com.zebra.mdna.enterprisebrowser&hl=en_US&gl=US)

### Datalogic Enterprise Browser

Datalogic restricts browsing to allowed sites. Its JavaScript interface gives web applications access to the barcode scanner. The default Favorites screen lists sites for the operator. Check the device and firmware support table before deployment.

[Source 1](https://datalogic.github.io/browser/overview/) · [Source 2](https://datalogic.github.io/) · [Source 3](https://github.com/datalogic/browser-s2d/releases)

### Honeywell Enterprise Browser

Honeywell provides a managed web client for Android mobile computers. Its guide describes installation with Honeywell Launcher through Client Pack. Open Enterprise Browser from All Apps. Use the action bar to choose a portal when multiple portals are enabled.

[Source 1](https://automation.honeywell.com/content/dam/honeywell-edam/sps/ppr/en-us/public/products/mobile-computers/common/documents2/sps-ppr-935-098.pdf) · [Source 2](https://automation.honeywell.com/au/en/software/productivity-solutions/browsers-and-emulators/enterprise-browser)

### Ivanti Velocity Web Client

Velocity supports web applications and terminal sessions. This profile covers only its web host mode and barcode input. An operator works in a configured web session. Administrators can adapt the application layout and validate scanned data.

[Source 1](https://play.google.com/store/apps/details?hl=en&id=com.wavelink.velocity) · [Source 2](https://help.ivanti.com/wl/help/en_US/Velocity/3.x/admin/whatsNew.htm)

## Microcontroller Browsers

[Compare local readers](https://browsers.osintech.dev/#compare?ids=pip-arduino,paperweb,paperos-browser)

[Compare three ESP32 designs](https://browsers.osintech.dev/#compare?ids=babe32,microbrowser,tab5-web-display)

For the same web page, Babe32 parses HTML on the board, Microbrowser receives a document from a gateway and Tab5 Web Display shows image updates from a computer. Use **Rendering mode** to filter by that distinction. In the last two cases, check the gateway or host when considering page history and session data.

Follow a link and ask which machine reads the HTML. On a local reader the board turns the response into text or a layout. A gateway reader receives a document prepared elsewhere. A remote display receives pixels. The rendering mode alone cannot tell you which systems receive a URL.

These profiles describe publisher documentation and static project files. They do not establish performance, current site compatibility or behavior on physical boards.

### PIP Micro Web Browser

PIP v0.7 is a 2014 Arduino browser with joystick navigation. It follows embedded links on a 320 × 240 display. The board renders plain HTML without images, CSS or JavaScript. A cache file resides on the SD card.

[Source 1](https://github.com/zigwart/PIP-Arduino-Web-Browser) · [Source 2](https://github.com/zigwart/PIP-Arduino-Web-Browser/blob/d3adb4a8ad370d61c0cf92bb86ef043876946d5c/README.md)

### PaperWeb

The final standalone version, 1.3.0, presents text and selectable links. The developer continued the browser in PaperOS. PaperWeb reads HTML as it arrives and skips CSS and JavaScript. Press D to save a text copy on SD.

[Source 1](https://github.com/Artem76228/PaperWeb) · [Source 2](https://github.com/Artem76228/PaperWeb/blob/94e4762fab9d795dbd0764144a47d0294e92e5db/README.md)

### PaperOS Browser

The integrated PaperOS browser supports three tabs with separate navigation histories, bookmarks and find-in-page. The layout engine handles selected CSS rules. It recognizes certain redirect patterns without running website JavaScript.

[Source 1](https://github.com/Artem76228/PaperOS) · [Source 2](https://github.com/Artem76228/PaperOS/blob/9f021cfb0bf45be5c5cafd9822a5675cbee443e9/README.md) · [Source 3](https://docs.m5stack.com/en/core/Cardputer)

### Babe32

Babe32 displays text, links and forms on a 480 × 320 touchscreen. Images are optional. The board parses HTML locally. Page requests can use a fallback proxy and a separate service resizes thumbnails. The author reports that the device accepts any TLS certificate.

[Source 1](https://github.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display) · [Source 2](https://github.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display/blob/c427ecd4186af3325cc7305a236aaad18e053753/README.md) · [Source 3](https://github.com/alunmorris/babe32-ESP32-web-browser-for-cheap-black-display/blob/c427ecd4186af3325cc7305a236aaad18e053753/src/fetcher.cpp)

### Microbrowser

Microbrowser reads public websites through a local gateway. Its native applications use a separate scripting system. The gateway extracts text, links and images into a bounded document. Static reading skips website JavaScript. Only an explicitly approved interactive request runs it in Chromium on the gateway.

[Source 1](https://github.com/leopck/microbrowser) · [Source 2](https://github.com/leopck/microbrowser/blob/05ca594660c1a850fdfe40625ffede7be6182afe/README.md) · [Source 3](https://github.com/leopck/microbrowser/blob/05ca594660c1a850fdfe40625ffede7be6182afe/gateway/README.md)

### Tab5 Web Display

Tab5 Web Display turns an M5Stack Tab5 into a remote touchscreen for a browser running on a computer. A Python server runs Chromium on the host and sends changed image regions over Wi-Fi. The board returns touch, keyboard and mouse input.

[Source 1](https://github.com/yejun/tab5-web-display) · [Source 2](https://github.com/yejun/tab5-web-display/blob/b9bfd23c9dfe1283ddefef9b341523156d56437e/README.md) · [Source 3](https://docs.m5stack.com/en/core/Tab5)

## Kiosk Browsers

[Compare three KioWare deployments](https://browsers.osintech.dev/#compare?ids=kioware-classic,kioware,kioware-os) · [Compare Linux kiosk systems](https://browsers.osintech.dev/#compare?ids=porteus-kiosk,kioware-os)

[Compare current and Classic clients](https://browsers.osintech.dev/#compare?ids=sitekiosk-classic,sitekiosk-online,kioware-classic,kioware)

Check the edition before applying a vendor notice. SiteKiosk lists separate dates for Android sales and Windows support. KioWare renamed its Internet Explorer line Classic when it introduced a separate Windows product based on Chromium.

[Compare SiteKiosk Online, KioWare and SureFox](https://browsers.osintech.dev/#compare?ids=sitekiosk-online,kioware,surefox)

Check the client platform first. SiteKiosk Online offers an engine choice on Windows. KioWare documents different browser components for Windows and Android. SureFox has separate settings for inactivity and clearing data. These are vendor descriptions. The actual result depends on the deployed configuration.

[Compare dedicated apps](https://browsers.osintech.dev/#compare?ids=fully-kiosk-browser,kiosk-browser-lockdown,kiosk-pro-lite)

[Compare browser modes and managed web apps](https://browsers.osintech.dev/#compare?ids=edge-kiosk,firefox-kiosk,chromeos-web-kiosk)

[Compare Porteus Kiosk and iCab kiosk mode](https://browsers.osintech.dev/#compare?ids=porteus-kiosk,icab-kiosk)

Use **Kiosk deployment** to distinguish dedicated applications, browser modes, managed web apps and kiosk operating systems. Edge and Firefox use their regular product icons. The Chrome mark identifies the platform browser for the ChromeOS deployment. A managed site can have its own icon.

For a shared terminal, check three things separately. Which sites can the visitor open? What keeps them inside the app? What happens to the previous visitor’s data? An idle timer may simply return to the first page. Confirm cookie, form and file cleanup on the deployed configuration before letting visitors enter personal data.

### Fully Kiosk Browser & Lockdown

Fully displays a website or local content in a full-screen Android kiosk. Operators can restrict URLs and configure remote administration. An idle timer can reload the page. The administrator can configure which data to clear on reload.

[Source 1](https://www.fully-kiosk.com/) · [Source 2](https://play.google.com/store/apps/details?id=de.ozerov.fully&hl=en_US) · [Source 3](https://www.fully-kiosk.com/docs/en/faq/badweb)

### Kiosk Browser Lockdown

ProCo IT provides a restricted browser for public terminals and digital signs. This profile covers its standalone Android app. The operator sets the default launcher and controls exit with a password. Check timeout and data clearing settings for the installed edition.

[Source 1](https://play.google.com/store/apps/details?id=com.procoit.kioskbrowser&hl=en_US) · [Source 2](https://www.android-kiosk.com/help/what-browser-engine-does-kiosk-browserlauncher-built-in-browser-use/) · [Source 3](https://www.android-kiosk.com/release-notes/)

### Kiosk Pro Lite

Kiosk Pro Lite presents web content and forms on an iPad. Operators can restrict navigation or disable touch for signage. An idle timer returns visitors to the starting point. Preventing exit requires a separate restriction through Guided Access or supervised Single App Mode.

[Source 1](https://apps.apple.com/us/app/kiosk-pro-lite/id409906264) · [Source 2](https://www.kioskgroup.com/software)

### Microsoft Edge kiosk mode

Edge offers full-screen signage for one site and a public browsing mode with multiple tabs. Both use InPrivate sessions. A configured idle timeout closes Edge. Automatic relaunch requires a separate mechanism such as Windows Assigned Access.

[Source 1](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode)

### Firefox kiosk mode

Firefox hides browser controls for full-screen use. The macOS system menu remains available. Linux requires a desktop without a unified menu. Private browsing is a separate launch option. Mozilla recommends a private window and restrictions on keyboard access for public use.

[Source 1](https://support.mozilla.org/en-US/kb/firefox-enterprise-kiosk-mode) · [Source 2](https://github.com/mozilla-firefox/firefox)

### ChromeOS web kiosk

Administrators can assign a website, progressive web app or isolated web app to a managed ChromeOS kiosk. Google documents automatic permission grants for the configured origin, including camera and microphone access without a visitor prompt. Review additional allowed origins for sites and PWAs.

[Source 1](https://support.google.com/chrome/a/answer/9781496?hl=en)

### Porteus Kiosk

This Linux system opens Firefox or Google Chrome at a configured homepage on boot. The administrator chooses the browser. An idle restart requires a configured timeout. Persistence settings can retain visitor data across browser restarts. A screen lock preserves the session.

[Source 1](https://porteus-kiosk.org/) · [Source 2](https://porteus-kiosk.org/parameters.html#session_idle) · [Source 3](https://porteus-kiosk.org/parameters.html#persistence)

### iCab kiosk mode for Mac

The Mac browser fills the screen and restricts access to other applications. The release notes document controls for tabs and the favorites toolbar. Version 6.0.10 added the option to disable tabs. Verify data cleanup between visitors separately from full-screen restrictions.

[Source 1](https://www.icab.de/news.html) · [Source 2](https://www.icab.de/)

### SiteKiosk Online

SiteKiosk Online manages kiosk and signage clients. Windows uses Electron with Chromium by default and offers WebView2 for web content. Android uses the system WebView. The vendor describes an idle reset that ends the visitor session, closes windows, clears cookies and downloads and reloads the start page. Confirm the active policy on each client.

[Source 1](https://www.sitekiosk.com/) · [Source 2](https://www.sitekiosk.com/sitekiosk-online-version-history/) · [Source 3](https://sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=26914) · [Source 4](https://www.sitekiosk.com/wp-content/uploads/sitekiosk-en.pdf#page=6) · [Source 5](https://www.sitekiosk.com/wp-content/uploads/sitekiosk-en.pdf#page=19)

### KioWare

KioWare restricts access to the desktop and browser. The vendor identifies Chromium Embedded Framework on Windows and Android System WebView on Android. This profile excludes Classic and KioWare OS. The Android listing describes a timed return to the start page that clears cookies and cache. Verify Windows reset settings separately.

[Source 1](https://www.kioware.com/) · [Source 2](https://www.kioware.com/kiosk-software-product-comparison/) · [Source 3](https://account.kioware.com/examples.aspx?id=6) · [Source 4](https://play.google.com/store/apps/details?id=com.adsi.kioware.client.mobile.app)

### SureFox Kiosk Browser

SureFox restricts browsing to approved sites. SureFox 16.00000 for Android uses the platform WebView API. The iPhone and iPad listing covers one universal app, version 3.25.1. Android idle actions include returning home, turning off the screen or exiting SureFox. On iOS, separate options clear cookies and the app cache when returning home. Google Play lists cache clearing after Android reboot for 16.00000. The direct APK matches the listing on package ID, version name and SDK levels. Binary equivalence is unverified.

[Source 1](https://docs.42gears.com/v2/surefox-android/introduction/) · [Source 2](https://play.google.com/store/apps/details?id=com.gears42.surefox) · [Source 3](https://docs.42gears.com/v2/surefox-android/configure-surefox-settings/configure-browser-preferences/idle-timeout) · [Source 4](https://docs.42gears.com/v2/surefox-ios/introduction) · [Source 5](https://docs.42gears.com/v2/surefox-ios/configure-surefox-settings/browser-preferences/browser-prefer) · [Source 6](https://apps.apple.com/us/app/surefox-kiosk-browser/id672615828) · [Android release note](https://www.42gears.com/blog/feature-roundup-android-october-2026/)

#### SureFox engine evidence, 30 December 2026

| Platform | Reviewed material | Finding |
| --- | --- | --- |
| Android | 42Gears direct APK 16.00000, version code 4000 | A SureFox class extends the platform WebView. The provider depends on the device. |
| iOS | App Store 3.25.1 | The only explicit WKWebView reference found in the release history was for 2.19 on 14 July 2017. |
| iPadOS | Same universal App Store release | The iPad listing confirms compatibility. The rendering implementation remains unverified. |

**Android.** The [42Gears installation page](https://docs.42gears.com/v2/surefox-android/getting-started/get-started) linked to `https://mars.astrouploads.com/support/inout/surefox.apk`. The manifest identifies `com.gears42.surefox`. The reviewed package has SHA-256 `feb69c44be8e84661482594128edd8142c2ce569215420aee266942786c32650`.

In `classes.dex`, the superclass of `com.gears42.surefox.l2` is `android.webkit.WebView`. Its method references include `loadUrl` and `clearCache`. The app also defines a WebViewClient subclass. This static check identifies the API in this package. It cannot establish which provider runs on a given device, when the cache is cleared or whether every page uses this path. The [Android package API](https://developer.android.com/reference/android/webkit/WebView#getCurrentWebViewPackage()) explains how the active provider is identified. The Google Play binary was not tested.

**Android distribution comparison.** [42Gears](https://docs.42gears.com/v2/surefox-android/getting-started/get-started) links to both distribution channels. The [US Google Play listing](https://play.google.com/store/apps/details?id=com.gears42.surefox&hl=en_US&gl=US) showed an update dated 30 July 2026. The direct download returned the same SHA-256 as the APK identified above.

| Evidence | Direct APK manifest | Google Play listing |
| --- | --- | --- |
| Package | `com.gears42.surefox` | `com.gears42.surefox` |
| Version name | 16.00000 | 16.00000 |
| Version code | 4000 | Unverified |
| Minimum / target API | 21 / 36 | 21 / 36 |
| Cache after reboot | No runtime test | Release notes describe automatic clearing of the SureFox cache. |

The SHA-256 fingerprint of the certificate in the direct APK’s `META-INF/CERT.RSA` is `fb58cc47ae958b2a87c33a80d3c712e4af32bdc8dde55e528046a556b8899453`. This identifies the embedded certificate only. The Play package, signing certificate and any device-specific splits were unavailable for comparison. Matching metadata cannot establish code identity. The reboot note does not establish cookie or site storage removal on logout.

**Which package supplies WebView?** [Chromium’s provider table](https://chromium.googlesource.com/chromium/src/+/HEAD/android_webview/docs/webview-providers.md) distinguishes two common Android 10+ configurations. [42Gears describes the older Chrome arrangement](https://techblogs.42gears.com/webkit-provider-changes-in-various-android-versions/) for Android 7–9.

| Android configuration | Default provider | What can differ |
| --- | --- | --- |
| 10+ with Google Mobile Services | Google Android System WebView Stable (`com.google.android.webview`) | Beta, Dev or Canary may be selected. |
| 10+ stock AOSP | AOSP WebView (`com.android.webview`) | Device vendors can customize the list of eligible packages. |
| 7–9 with Chrome as provider | Google Chrome | Android System WebView can take over when Chrome is disabled. |

On a device under review, read **Current WebView package** in `adb shell dumpsys webviewupdate`. Record its package name and version alongside the OS build and SureFox distribution. An installed package or a preferred provider alone does not establish the current selection. To confirm what the app loaded, obtain an in-process `getCurrentWebViewPackage()` result after WebView initialization. No device observation is included here.

**Apple devices.** [Apple’s public lookup](https://itunes.apple.com/lookup?id=672615828&country=us) identifies the universal app `com.gears42.SureFox` and release 3.25.1 dated 1 October 2026. [Browser preferences](https://docs.42gears.com/v2/surefox-ios/configure-surefox-settings/browser-preferences/browser-prefer) describe WebView scrolling behavior without naming the class. The [release history](https://apps.apple.com/us/app/surefox-kiosk-browser/id672615828) does not confirm which engine 3.25.1 uses. The catalog keeps both current engine fields open so a historical reference cannot match a current engine filter.

**What can we infer for iPhone and iPad?** The [US](https://itunes.apple.com/lookup?id=672615828&country=us), [German](https://itunes.apple.com/lookup?id=672615828&country=de) and [Japanese](https://itunes.apple.com/lookup?id=672615828&country=jp) storefronts all returned app ID `672615828`, the same bundle ID, version and release date, the `iosUniversal` flag and a minimum OS version of 13.0. All three list both iPhone and iPad models. The release notes for 3.25.1 describe maintenance only. Matching metadata cannot establish that the binaries or browsing paths are identical.

[App Review Guideline 2.5.6](https://developer.apple.com/app-store/review/guidelines/#software-requirements) makes WebKit the expected engine for ordinary App Store web browsing. WKWebView is a specific WebKit view class. The rule alone cannot identify that class in SureFox.

| Platform | Where Apple documents alternative engines with special entitlements | SureFox 3.25.1 |
| --- | --- | --- |
| iPhone | [EU](https://developer.apple.com/support/alternative-browser-engines/) from iOS 17.4 and [Japan](https://developer.apple.com/support/alternative-browser-engines-jp/) from iOS 26.2 | No build-specific confirmation of the engine or view class. |
| iPad | [EU](https://developer.apple.com/support/alternative-browser-engines/) from iPadOS 18. The Japanese provision cited here covers iOS. | No independent confirmation of the iPad rendering path. |

The storefront responses do not expose signed entitlements. Regional eligibility alone says nothing about whether 42Gears uses an alternative engine.

### SiteKiosk Classic

The catalog uses the Android 2.11 build 8554 launcher icon. The Windows installer has separate setup artwork.

The Windows Chrome skin uses Chromium. Older Windows releases also documented Internet Explorer. Android 2.11.8554 uses the system WebView and supports up to Android 10. The vendor plans no further Android updates. New Android sales ended on September 15, 2026. Windows support ends on December 31, 2030. Classic Windows 9.8 guidance lists logout by button or screensaver for Chrome. Only IE offered logout on last window close. HTML5 storage cleanup uses temporary file deletion in Chrome and a separate DOM storage option with restart in IE from 9.7.

[Source 1](https://www.sitekiosk.com/eu/sitekiosk-classic-windows-version-history/) · [Source 2](https://www.sitekiosk.com/eu/sitekiosk-classic-android-version-history/) · [Source 3](https://www.sitekiosk.com/eu/news/sitekiosk-classic-pricing-portfolio-adjustments-2026/) · [Source 4](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=26351) · [Source 5](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=25910) · [Source 6](https://www.sitekiosk.com/eu/software-downloads/)

#### Android compatibility and maintenance

The [Android release history](https://www.sitekiosk.com/eu/sitekiosk-classic-android-version-history/) lists 2.11.8554 dated July 9, 2021 as its latest entry. That release added Android 10 support. [Support confirmed the Android 10 ceiling](https://www.sitekiosk.com/eu/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=26865) in August 2025 when asked about Android 11. In a [March 2026 reply about Android 13](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=26922), the vendor ruled out further Classic Android updates or adaptations.

The [portfolio notice](https://www.sitekiosk.com/eu/news/sitekiosk-classic-pricing-portfolio-adjustments-2026/) ended new Android purchases on September 15, 2026. It gives a maintenance and support deadline of December 31, 2030 for Windows only. The Android download remains listed. Neither its availability nor the sales cutoff establishes when assistance under an existing Android contract ends.

#### Windows session cleanup by browser skin

The [support response for 9.8 build 5779](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=25910) distinguishes closing a window from ending a session. The [storage FAQ](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=24020) describes the settings that apply once logout runs.

| Windows skin | How logout starts | How to configure HTML5 storage removal |
| --- | --- | --- |
| Chrome (Chromium) | Use the logout button or activate the screensaver. Closing the last window alone can leave the session open. | Keep **Delete Temporary Internet Files** enabled under Logout. The FAQ describes this as the default for new configurations. |
| Internet Explorer, including Metro IE | The last window closing can trigger logout if configured. | From 9.7, enable the additional IE DOM storage deletion option under Logout. It requires a SiteKiosk restart. Earlier IE skins lack that switch. |

[Support also documents cookie and temporary file deletion](https://www.sitekiosk.com/web/CustomerSupportCenter/ArticleDetails.aspx?ArticleID=25784) by default on logout and screensaver activation. Cookie deletion can be disabled across sites. Check the saved configuration before relying on those defaults.

These Windows instructions do not establish what survives on disk, whether IndexedDB or service worker caches are cleared, or whether server sessions are revoked. They do not cover Android WebView or SiteKiosk Online.

### KioWare Classic for Windows

KioWare lists Classic Lite 7.2.1 (May 2014), 7.6.0 (December 2017) and 7.7.0 (December 2018). The 7.2.1 fix did not affect Lite or Basic. The vendor listed 7.7.0 for Lite and Basic/Full. Lite was 11.8 MB and Basic/Full shared a 14.1 MB package. Lite, Basic and Full offered optional annual client support. Basic and Full shared client features, including printer retraction. Full added centralized management through KioWare Server or KioCloud. The 2019 chart marks remote monitoring for Full only. Entitlements for the separate Remote Monitoring model remain unverified. Final builds are unconfirmed. Authenticode signatures remain unverified. The 7.7.0 Lite and Basic/Full guides say clearing the cache at session end also clears cookies. Operators can limit cache removal to HTTPS or retain media files. A maximum of zero leaves a configured inactivity timer active. Queue cleanup targets the default printer and can miss locked jobs. Classic 7.x defaults remain unverified for Lite, Basic and Full.

[Source 1](https://www.kioware.com/new_releases_of_kioware_for_android__classic/) · [Source 2](https://account.kioware.com/news.aspx?nid=228) · [Source 3](https://account.kioware.com/examples.aspx?id=6)

#### Classic release and support evidence

| Vendor announcement | Editions explicitly identified | What it establishes |
| --- | --- | --- |
| [November 2015](https://www.kioware.com/kioware_classic_for_windows_new_release_/) | Lite, Basic, Full | Version 7.4.0 used the Classic name. |
| [October 2016](https://www.kioware.com/kioware_classic_for_windows_update/) | Lite, Basic, Full | Version 7.5.0 introduced tabbed browsing options. |
| [December 2017](https://www.kioware.com/new_releases_of_kioware_for_android__classic/) | Basic, Full | The 7.6.0 announcement names these editions. It does not settle the Lite version. |

#### Common Crawl release evidence

KioWare’s separate Lite, Basic and Full histories in CC-MAIN-2020-05 resolve an ambiguity in the joint announcement. Its Lite reference concerns Android 3.14, but the Windows Lite history independently lists 7.6.0.

| Version | Release month | Windows evidence |
| --- | --- | --- |
| 7.2.1 | May 2014 | All three histories list the version. The vendor says the local statistics fix did not affect Lite or Basic. A distinct Lite installer remains unverified. |
| 7.5.1 | March 2017 | All three histories list this maintenance release after 7.5.0. |
| 7.6.0 | December 2017 | The Lite history includes the browser scripting and popup fixes. The [earlier combined history](https://index.commoncrawl.org/CC-MAIN-2019-35-index?url=m.kioware.com%2Fclassic-windows%2Fversion_history&output=json) also marks scripting for Lite. |
| 7.7.0 | December 2018 | All three histories report fixes. The ChipDNA change applies to Basic and Full. The Windows trial page lists Lite (11.8 MB) and a shared Basic/Full package (14.1 MB). |

The [capture manifest](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) identifies the original vendor URLs, timestamps and compressed byte ranges. For each record, request bytes from `offset` through `offset + length - 1` inclusive from the archive URL. Decompress that gzip member and compare the entire uncompressed WARC record against `recordSha256`. The hashes identify archived pages, not installers.

The latest entry in the reviewed histories is 7.7.0. Neither the last entry nor the trial sizes establish a final build number or a support deadline.

The [July 2015 policy](https://www.kioware.com/original_kioware_for_windows_now_kioware_classic/) linked Classic maintenance to Internet Explorer support. [KioWare’s IE guidance](https://www.kioware.com/news_about_internet_explorer_end_of_support/) identifies 7.1.0 as the first Classic release supporting IE11. [Microsoft’s June 15, 2022 deadline](https://learn.microsoft.com/en-us/lifecycle/announcements/internet-explorer-11-end-of-support) concerned the IE11 desktop app on certain Windows versions. It cannot establish a single end date for KioWare Classic or an individual support agreement.

#### Archived Classic download records

| Capture (UTC) | Evidence | Limitation |
| --- | --- | --- |
| [April 16, 2020 · vendor RSS](https://arquivo.pt/noFrame/replay/20200416221355id_/https://www.kioware.com/news.rss) | Item 307 reports Classic for Windows 7.6.0. Item 287 reports 7.5.0. | The short descriptions omit edition names. These dates identify captures, not releases. |
| [January 1, 2021 · mobile homepage](https://arquivo.pt/noFrame/replay/20210101092636id_/https://m.kioware.com/) | The order form lists Windows Classic Lite, Basic and Full. The Classic link uses `www.kioware.com/download.aspx?m=Download&cat=KWClassic`. | The form contains no build numbers. This is a download category, not an installer. |
| [May 1, 2022 · mobile site index](https://arquivo.pt/wayback/cdx?url=m.kioware.com&matchType=host&output=json) | At 19:49:11 the **mobile** host returned HTTP 404 for the KWClassic path. At 19:49:39 its Classic history redirected to `/windows/Version_History` (HTTP 301). | The mobile 404 says nothing about the original **www** link. Neither response establishes a retirement date. |
| [May 1, 2022 · Windows history](https://arquivo.pt/noFrame/replay/20220501194935id_/https://m.kioware.com/Windows/Version_History) | The destination describes importing Classic XML settings into the newer Windows client. | The importer entry supplies no Classic installer version or factory settings. |

Common Crawl captured the original www trial listing separately from the mobile responses above. The download buttons submitted a form. No executable was recovered or run.

#### Identifying the Windows trial packages

The [dated captures](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) separate two similar download pages. In March 2019, the Classic page listed two Windows trials. The page with the extra `kwb=true` parameter listed a different product, **KioWare Classic Browser 7.3.0** (9.1 MB). The same distinction appears in early 2021.

| Windows trial | Version | Advertised size | Documentation |
| --- | --- | --- | --- |
| Lite | 7.7.0 | 11.8 MB | [KioWareLiteSetup.exe](https://account.kioware.com/docs.aspx?u=manualinstallation.html&p=1&v=7.7.0&t=2) |
| Basic and Full | 7.7.0 | 14.1 MB | [KioWareSetup.exe](https://account.kioware.com/docs.aspx?u=manualinstallation.html&p=1&v=7.7.0&t=4) |

The links open installation chapters. The filenames come from those manuals and the sizes are rounded values from the trial listings. Neither field uniquely identifies a file.

#### Where the Classic download link led

Nine [Common Crawl captures](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) of the same vendor URL from March 21, 2019 through May 6, 2021 list the two 7.7.0 trials above. A September 17, 2021 capture records an HTTP 301 redirect from `cat=KWClassic` to `cat=KWWindows`. A separate capture of that destination on the same day lists **KioWare for Windows 8.29** (121.5 MB). The redirect cannot date the end of Classic sales or support.

On December 30, 2026 the original www route returned HTTP 404. The [customer upgrade page](https://account.kioware.com/downloadupgrade.aspx) requires sign-in and does not publicly identify which historical packages are available. The Wayback Machine index returned HTTP 429.

**Signature status.** Neither trial has a verified publisher signature in this review. We found no published Authenticode report tied to either specific 7.7.0 file. The SHA-256 values in the manifest cover archived web records only. They cannot identify the signer, timestamp or contents of a Windows package. An unverified file should not be classified as unsigned.

#### Finding the original Lite manual

The [October 2019 vendor homepage](https://arquivo.pt/noFrame/replay/20191011094126id_/https://www.kioware.com/) linked **User Guides** to `www.kioware.com/docs.aspx`. The [legacy Lite FAQ](https://sales.kioware.com/faqs.aspx?id=2144795532) preserves two more precise addresses. The table records historical paths for archive searches.

| Help topic | Original path on www.kioware.com |
| --- | --- |
| Browser emulation | `/docs/kwl/?u=ConfigBrowserTab.html--browserEmulationMode` |
| Session-end browser cleanup | `/docs/kwl/?u=ConfigAttractTab.html--sessionEndBrowser` |

On December 30, 2026, searches of [Arquivo.pt’s KioWare index](https://arquivo.pt/wayback/cdx?url=kioware.com&matchType=domain&output=json) and exact URL histories returned no copy of those help pages. Among 4,742 indexed records reviewed, no successful capture identified a Classic installer by an EXE, MSI or ZIP extension. This check cannot exclude files behind forms, on other hosts or under extensionless URLs. The surviving links do not identify a manual revision or a default setting.

#### Original Windows manuals and trial packages

The archived [guide index and redirects](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) identify the documentation routes. In December 2018 both routes pointed to 7.6.0. In April 2021 the Lite route pointed to 7.7.0. The vendor still serves the following chapters on its account site.

| Windows edition | Installation chapter and documented filename | Session controls |
| --- | --- | --- |
| Lite | [7.7.0 installation](https://account.kioware.com/docs.aspx?u=manualinstallation.html&p=1&v=7.7.0&t=2) · `KioWareLiteSetup.exe` | [7.2.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.2.0&t=2) · [7.5.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.5.0&t=2) · [7.6.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.6.0&t=2) · [7.7.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.7.0&t=2) |
| Basic and Full | [7.7.0 installation](https://account.kioware.com/docs.aspx?u=manualinstallation.html&p=1&v=7.7.0&t=4) · `KioWareSetup.exe` | [7.2.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.2.0&t=4) · [7.6.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.6.0&t=4) · [7.7.0](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.7.0&t=4) |

The filenames come from the manuals. There is no verified executable or installer digest in this review. The Lite guide selector jumps from 7.2.0 to 7.3.0. Requesting 7.2.1 returned the 7.7.0 chapter, so the version history remains the source for 7.2.1.

#### Annual coverage and retirement

[Archived Classic pricing pages](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) describe optional annual support for the kiosk client in all three editions. The dates below are capture dates. The terms do not guarantee support today.

| Windows edition | Pricing pages reviewed | Scope of support |
| --- | --- | --- |
| Lite | December 19, 2018 and April 14, 2021 | One-time kiosk license with optional annual upgrades. The [Lite support FAQ](https://account.kioware.com/faqs.aspx?id=-576862307) specifies 30 days of phone support and updates with a license purchase. |
| Basic | December 19, 2018 and May 6, 2021 | One-time kiosk license with optional annual upgrades. No separate Basic support deadline appears in the pricing sheet. |
| Full | December 19, 2018 and May 6, 2021 | Optional annual client coverage. KioCloud included support with its annual subscription. The self-hosted server had a separate annual support charge. |

The [general maintenance FAQ](https://account.kioware.com/faqs.aspx?id=-2060584041) describes a 30-day window without annual coverage and phone assistance and updates throughout a paid contract year. It does not name Classic Basic or Full. The Lite FAQ names Lite without identifying a particular release. Neither FAQ sets a 30-day lifetime for the software.

The [2016 renewal instructions](https://www.kioware.com/renew-kioware-support/) set the annual renewal date to the anniversary of the first purchase. The account’s maintenance status shows the actual contract end date separately. [Annual coverage](https://account.kioware.com/supportrenewal.aspx) included technical assistance and upgrade access. The December 2017 announcement required current coverage for upgrades.

The archived January 2020 and September 2021 annual policies say that later purchases were prorated to the first renewal date. After a lapse, access to upgrades required payment for missed years. These historical terms give no separate retirement dates for Lite, Basic or Full. An expired agreement establishes the customer’s coverage status only. The historical renewal instructions do not establish that Classic renewals are available today.

#### Classic Basic and Full licenses

The [7.7.0 licensing chapter](https://account.kioware.com/docs.aspx?u=confighelpmenu.html&p=1&v=7.7.0&t=4) lists Basic, Remote Monitoring and Full as distinct model choices. A shared download alone cannot identify the licensed model. The [archived product descriptions](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) captured on March 5, 2021 explain what the two editions offered.

| Capability | Classic Basic | Classic Full |
| --- | --- | --- |
| Local session cleanup | Cache, cookies and print queue | Same client features as Basic |
| Peripheral support | Automatic printer retraction, security mats, proximity switches, magnetic stripe and barcode readers | Same client features as Basic |
| Remote XML configuration | Available | Available |
| Central management console | Outside the advertised Basic feature set | Self-hosted KioWare Server or hosted KioCloud for health monitoring, usage reports and content delivery |

The Full product page explicitly says its client had the same features as Basic. A remote XML update alone therefore cannot identify Full. The [pricing terms](#annual-coverage-and-retirement) distinguish a Full client license from the cost of the management service. The product pages describe capabilities across the Classic line. They do not guarantee compatibility with a particular printer or driver.

#### Remote Monitoring in Classic

The [Windows Product Comparison archived on February 16, 2019](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) has separate columns for Chromium and Internet Explorer. In the **Classic** columns on page 3, only Full has checkmarks for remote monitoring and server-side management. Basic and Lite have blank cells. On page 1, automatic printer retraction is marked for Basic and Full.

The [7.2.0 license dialog](https://account.kioware.com/docs.aspx?u=confighelpmenu.html&p=1&v=7.2.0&t=4) and [7.7.0 license dialog](https://account.kioware.com/docs.aspx?u=confighelpmenu.html&p=1&v=7.7.0&t=4) list **Remote Monitoring** alongside Basic and Full. The chart has no separate column for this model. Its name alone does not establish whether it included the Basic client features, content delivery or the full management console.

The [7.7.0 Kiosk Management tab](https://account.kioware.com/docs.aspx?u=configservertab.html&p=1&v=7.7.0&t=4) also uses **Remote Monitoring** as a checkbox. When enabled, the kiosk can send health heartbeats, urgent equipment alerts such as low paper, and Windows Event Log entries to KioWare Server. This describes the control. It does not define the rights of the similarly named license.

#### Classic printer support

| Task | Documented scope in the shared 7.7.0 manual |
| --- | --- |
| Print output | [External Devices](https://account.kioware.com/docs.aspx?u=configextdevicestab.html&p=1&v=7.7.0&t=4) lists Boca Lemur USB, Hengstler C-56, Stimare STIMA-OEM and Zebra ZXP Series 8 among output types. The Raw Windows Printer option names FutureLogic and Zebra series. |
| Monitor a queue | [Windows Print Queue](https://account.kioware.com/docs.aspx?u=configservertab.html&p=1&v=7.7.0&t=4) watches the selected queue, using the default printer if the name is blank. Queue monitoring alone cannot establish paper levels. |
| Monitor printer status | The [Printer Language Monitor](https://account.kioware.com/docs.aspx?u=configtoolsmenu.html&p=1&v=7.7.0&t=4) uses Printer Job Language (PJL) for local printers and reports status through heartbeats. The Tools chapter excludes network printers from this feature. This restriction concerns PJL monitoring specifically. |
| Retract paper | [Session End Devices](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.7.0&t=4) requires a printer with programmable retraction. Windows identifies the printer by its spooler name. Clearing queued jobs cannot pull back a printed sheet. |

An output entry does not guarantee a matching driver, a low-paper sensor, PJL reporting or retraction. Check each capability against the exact hardware and connection.

#### Classic session cleanup evidence

**Cache and cookies.** All the linked session chapters describe the same dependency. Enabling cache removal also removes cookies, even when the cookie checkbox is clear. Cache rules can retain media or target HTTPS content. The print queue and session-end URL have separate controls. The Windows spooler option targets the default printer. Jobs locked by the spooler or already sent to the printer may survive. Ending a session immediately after submitting a job can also cancel a wanted printout.

**Illustrations and defaults.** The [Lite example](https://account.kioware.com/documentation/windowsclassic/kwl/7.7.0/pages/attractTab.png) shows a 120-second inactivity timer, no maximum duration and unchecked cache and cookie boxes. The [Basic/Full example](https://account.kioware.com/documentation/windowsclassic/kwf/7.7.0/pages/attractTab.png) shows a disabled inactivity control, a 10,000-second maximum and a checked cache box with the cookie box unchecked. Under the documented rule, that second configuration still clears cookies. The illustrations recur across versions and do not establish factory settings.

The [IE-based Lite FAQ](https://sales.kioware.com/faqs.aspx?id=2144795532) references clearing cache and cookies. The [2011 session-end guidance](https://www.kioware.com/security-features-for-self-service-deployments/) describes returning to the attract screen, clearing cache, cookies and the print queue, and optionally visiting a cleanup URL. It predates the Classic name. Neither source specifies the factory settings for 7.5.0 or 7.6.0.

#### Session timers and reset behavior

The [Lite session chapter](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.7.0&t=2) and [shared Basic and Full chapter](https://account.kioware.com/docs.aspx?u=configattracttab.html&p=1&v=7.7.0&t=4) describe these controls for Windows Classic 7.7.0.

| Control | Effect in Lite, Basic and Full |
| --- | --- |
| Max Session Time | Zero removes the total time limit. A configured inactivity timer can still end the session. |
| Activate Timer | The idle timeout works without attract screens. In that configuration the kiosk returns to the start page. Operators can set different timeouts for individual pages. |
| Use Session End URL | Loading this page clears screen session variables. Operators can set the display duration and prevent user input from interrupting it. The manuals do not promise that visiting the page invalidates a remote login. |
| Reset Volume | Restores the configured system volume independently of browser cleanup. |

The shared Basic and Full chapter also describes **Session End Devices**, including paper retraction on compatible printers. This physical action is separate from deleting a queued job. Both editions advertised this capability. The manual gives no factory selection for a particular device.

The [Lite File menu](https://account.kioware.com/docs.aspx?u=configfilemenu.html&p=1&v=7.7.0&t=2) and [Basic and Full File menu](https://account.kioware.com/docs.aspx?u=configfilemenu.html&p=1&v=7.7.0&t=4) describe **Reset to Defaults** as starting a clean configuration in the configuration tool. Both distinguish saving kiosk settings from saving an XML file. Neither lists the resulting checkbox values. A configuration reset and the cleanup performed after a visitor leaves are separate operations.

#### Factory settings by Classic edition

The [archived Configuration Tool pages](https://github.com/bormaxi8080/browsers-antidetect/blob/main/reports/2026-12-30/kioware-classic.json) for Lite and Full (March 5, 2021) and Basic (April 14, 2021) identify the start page URL as the only required entry. They describe all other entries as optional or prefilled without naming which cleanup boxes are checked. All three editions could load a shared XML configuration at startup. A kiosk observed after that update reflects deployment settings. To establish a factory value, look for an explicit initial value for the matching edition and version before an XML import or management policy.

| Classic edition reviewed | Session duration and inactivity defaults | Cache and cookie defaults | Evidence from earlier releases |
| --- | --- | --- | --- |
| Lite 7.7.0 | Unverified | Unverified | See the Lite example above. |
| Basic 7.7.0 | Unverified | Unverified | The shared manual does not identify a Basic preset. |
| Full 7.7.0 | Unverified | Unverified | The shared manual does not identify a Full preset. |
| Lite 7.5.0 | Unverified | Unverified | [Lite 6.3.0](https://www.kioware.com/new_versions_of_kioware_lite_and_basic_ship/) offered a choice to remove only HTTPS data or retain only media files in the cache. [Lite 6.5.0](https://www.kioware.com/kioware_lite_version_650_released/) supported a session time limit. |
| Basic 7.6.0 | Unverified | Unverified | [Kiosk Basic 6.5.0](https://www.kioware.com/kioware_kiosk_basic_version_650_released/) supported a session time limit. The release note gives no preset duration. |
| Full 7.6.0 | Unverified | Unverified | The [Classic 7.4.0 announcement](https://www.kioware.com/kioware_classic_for_windows_new_release_/) describes inherited features. It gives no initial cleanup values for Full. |

A maximum session duration limits even an active session. An inactivity timer responds to a lack of input. Neither value tells an operator which data is removed. The [Windows attract screen instructions](https://www.kioware.com/attract-screens-on-your-kiosk/) describe the timer, session-end actions and display mode separately. The stated default of local folder contents refers to what the screen displays. It gives no evidence about a Classic cleanup preset.

For each edition, use the original versioned manual or a pristine settings record from the named build. Check cookie and cache exceptions, print queue cleanup and the session-end URL separately. The [8.38 importer](https://sales.kioware.com/docs.aspx?p=3&t=4&u=configtool.html&v=8.38#KWCLSettImport) can transfer Classic settings to a newer client. A migrated configuration cannot establish Classic factory values. Actual retention and server sign-out still require separate tests.

### KioWare OS for Linux

KioWare OS combines a Debian-based system with a Chromium browser. The vendor describes x86-64 systems and selected single-board computers, including Raspberry Pi. The configuration tool can clear the clipboard and print queue or navigate to a specified URL at session end. Verify cookie and site storage removal separately.

[Source 1](https://account.kioware.com/news.aspx?nid=254) · [Source 2](https://sales.kioware.com/docs.aspx?p=4&t=6&u=introduction.html&v=1.0) · [Source 3](https://sales.kioware.com/docs.aspx?p=4&t=6&u=installation.html&v=1.0)

## Embedded Runtimes

[Compare Android components and Amazon WebView](https://browsers.osintech.dev/#compare?ids=android-system-webview,geckoview,amazon-webview) · [Compare platform controls](https://browsers.osintech.dev/#compare?ids=android-system-webview,wkwebview,webview2)

[Compare three WebKit integrations](https://browsers.osintech.dev/#compare?ids=webkitgtk,wpe-webkit,ultralight) · [WebKitGTK release tracker](https://browsers.osintech.dev/#ecosystem?view=releases&browser=webkit)

WebKitGTK integrates with GTK applications. WPE targets embedded devices, while Ultralight offers a rendering SDK for custom interfaces. Each has its own release process. The WebKitGTK feed reports upstream releases and cannot identify the libraries installed on a particular system.

[Compare Tauri, NW.js and Electron](https://browsers.osintech.dev/#compare?ids=tauri,nwjs,electron)

For Tauri, start with the target OS and identify the selected WebView. For NW.js and Electron, start with the runtime distributed with the app. For example, updating the default desktop browser cannot establish which Chromium build an NW.js app uses.

[Compare Chromium integrations](https://browsers.osintech.dev/#compare?ids=cef,qt-webengine,electron) · [WPE WebKit](https://browsers.osintech.dev/#resource/wpe-webkit)

Use **Runtime type** to narrow the list. A platform WebView exposes a system or shared control. An embeddable library lets an application integrate an engine. An application framework also provides the app environment. An embedded port adapts an engine to a device platform.

A runtime draws web content inside a host application. Record the host version, runtime build and operating system separately. Two apps on the same device can ship different engines. Check how the host chooses a profile before drawing conclusions about shared cookies, permissions or private sessions.

### Android System WebView

Google supplies a Chromium component for apps that embed web pages through Android WebView. Check the active provider package and version. Google Play can update the component independently of the host app.

[Source 1](https://play.google.com/store/apps/details?id=com.google.android.webview) · [Source 2](https://developer.android.com/reference/androidx/webkit/WebViewCompat) · [Source 3](https://chromium.googlesource.com/chromium/src/+/HEAD/android_webview/)

### GeckoView

GeckoView gives Android applications a self-contained Gecko engine. The application chooses the library version. The developer selects a Mozilla Maven dependency and ships the library with the app. Check the installed app build.

[Source 1](https://mozilla.github.io/geckoview/) · [Source 2](https://firefox-source-docs.mozilla.org/mobile/android/geckoview/consumer/geckoview-quick-start.html) · [Source 3](https://github.com/mozilla-firefox/firefox)

### WKWebView

Apple’s WebKit view displays content in native apps. The host can select a persistent or nonpersistent website data store. Record the installed system WebKit version alongside the app and OS release.

[Source 1](https://developer.apple.com/documentation/webkit/wkwebview) · [Source 2](https://developer.apple.com/documentation/webkit/wkwebsitedatastore) · [Source 3](https://webkit.org/blog/16439/webkit-features-in-safari-18-3/) · [Source 4](https://github.com/WebKit/WebKit)

### Microsoft Edge WebView2

WebView2 embeds Chromium in Windows applications. A host can create separate browsing profiles under one user data folder. Evergreen updates a shared runtime automatically. With Fixed Version the application distributor supplies runtime updates.

[Source 1](https://developer.microsoft.com/en-us/microsoft-edge/webview2/) · [Source 2](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/distribution) · [Source 3](https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/multi-profile-support)

### Amazon WebView for Fire TV

Fire OS hybrid apps can use Amazon WebView (AWV) through the Android WebView API. AWV and the Silk browser can differ in supported features. Check the AWV build on the specific Fire OS device. A Silk version alone cannot establish the embedded version.

[Source 1](https://developer.amazon.com/docs/fire-tv/web-hybrid-app-faq)

### Chromium Embedded Framework (CEF)

CEF exposes Chromium through native C and C++ interfaces. The host can control navigation, resource loading and menus. Identify the CEF binary distribution included with the app and its Chromium branch. Updating desktop Chrome does not replace those libraries.

[Source 1](https://github.com/chromiumembedded/cef) · [Source 2](https://cef-builds.spotifycdn.com/index.html) · [Source 3](https://github.com/chromiumembedded/cef/blob/master/LICENSE.txt)

### Qt WebEngine

Qt integrates Chromium into Qt Quick and Widgets applications. Views can share a profile or use an off-the-record profile. Qt selects a Chromium baseline and applies later security patches. Check the Qt WebEngine version and patch level together.

[Source 1](https://doc.qt.io/qt-6/qtwebengine-index.html) · [Source 2](https://doc.qt.io/qt-6/qtwebengine-overview.html) · [Source 3](https://doc.qt.io/qt-6/qtwebengine-platform-notes.html) · [Source 4](https://doc.qt.io/qt-6/qml-qtwebengine-webengineprofile.html) · [Source 5](https://github.com/qt/qtwebengine)

### Electron

Electron packages Chromium and Node.js for desktop applications. A host can choose persistent or in-memory session partitions. Check the Electron version shipped by the application and map it to Chromium using the Electron releases table.

[Source 1](https://www.electronjs.org/docs/latest/) · [Source 2](https://www.electronjs.org/docs/latest/api/session) · [Source 3](https://releases.electronjs.org/) · [Source 4](https://github.com/electron/electron)

### WPE WebKit

WPE brings WebKit to embedded Linux systems with hardware-accelerated rendering. The integrating application supplies the user interface. Compare the device package with WPE releases and vendor patches. A Safari release number does not identify a WPE build.

[Source 1](https://wpewebkit.org/) · [Source 2](https://webkit.org/wpe/) · [Source 3](https://wpewebkit.org/release/) · [Source 4](https://github.com/WebKit/WebKit)

### WebKitGTK

WebKitGTK brings WebKit to GTK applications, from embedded interfaces to desktop browsers. The GTK 4 API supports persistent and ephemeral network sessions. Compare the installed WebKitGTK package with upstream releases and the distribution’s patch history.

[Source 1](https://webkitgtk.org/) · [Source 2](https://webkitgtk.org/reference/webkitgtk/stable/class.NetworkSession.html) · [Source 3](https://webkitgtk.org/atom.xml) · [Source 4](https://github.com/WebKit/WebKit)

### Ultralight

Ultralight renders HTML interfaces in a single process and exposes JavaScriptCore to native code. This profile covers the public desktop SDKs. Check the SDK shipped with the host application. The renderer follows Ultralight releases independently of system WebKit.

[Source 1](https://ultralig.ht/) · [Source 2](https://docs.ultralig.ht/docs/about-javascript-interop) · [Source 3](https://ultralig.ht/download) · [Source 4](https://github.com/ultralight-ux/Ultralight)

### Tauri

Tauri 2 uses WebView2 on Windows, WebKitGTK on Linux, WKWebView on Apple platforms and Android System WebView on Android. Check the platform WebView separately from Tauri. A Windows installer can also ship a fixed WebView2 runtime.

[Source 1](https://v2.tauri.app/) · [Source 2](https://v2.tauri.app/reference/webview-versions/) · [Source 3](https://v2.tauri.app/distribute/windows-installer/) · [Source 4](https://github.com/tauri-apps/tauri/blob/dev/publiccode.yml) · [Source 5](https://github.com/tauri-apps/tauri)

### NW.js

NW.js combines Chromium and Node.js in a desktop runtime. The SDK build includes DevTools and the Normal build omits them. Match the packaged NW.js version to its Chromium and Node.js versions in the project release notes.

[Source 1](https://nwjs.io/) · [Source 2](https://nwjs.io/downloads/) · [Source 3](https://docs.nwjs.io/For%20Users/Advanced/Build%20Flavors/) · [Source 4](https://docs.nwjs.io/References/App/) · [Source 5](https://github.com/nwjs/nw.js/blob/main/LICENSE) · [Source 6](https://github.com/nwjs/nw.js)
