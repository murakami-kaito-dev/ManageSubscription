// 【広告（AdMob）】2026-11-29 に再有効化。無料会員だけに下部バナーを出す。
//
// - プレミアム会員には広告 SDK を一切起動しない（同意画面も ATT も出さない）。
//   SDK の起動は、無料会員の画面にバナー枠（BannerAdSlot）が載ったときに初めて行う。
// - 起動の順序はスキマブロック（kuso_game）と同じ：UMP 同意 → ATT → MobileAds.initialize。
// - ユニット ID：Release＝本番 / Debug＝Google 公式テスト ID（開発中に本番広告を
//   誤タップしないため）。App ID は ios/Runner/Info.plist の GADApplicationIdentifier。
// - google_mobile_ads は 5.3.1 固定（Flutter 3.24 で使える最終系統）。中身の iOS SDK 11.x は
//   2026-02 に非推奨、2027 年 Q2 にサンセット予定 → それまでに Flutter を上げて 6.x 以降へ。
import 'dart:async';
import 'dart:io';

import 'package:app_tracking_transparency/app_tracking_transparency.dart';
import 'package:flutter/foundation.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';

/// Master switch for advertising. When false the AdMob SDK is never started and
/// no banner is built.
const bool kAdsEnabled = true;

/// AdMob wrapper (consent → ATT → SDK init, then banners). Free tier only: the
/// caller ([BannerAdSlot]) never asks for ads while the user is premium, so a
/// premium user never sees a consent form or the tracking prompt.
class AdService {
  AdService._();
  static final AdService instance = AdService._();

  // サブスク家計簿（iOS）home_banner。広告 ID は秘密情報ではない。
  static const String _iosBanner = 'ca-app-pub-5314442621071950/8251253358';
  // Google-provided test unit IDs.
  static const String _iosTestBanner =
      'ca-app-pub-3940256099942544/2934735716';
  static const String _androidTestBanner =
      'ca-app-pub-3940256099942544/6300978111';

  /// Release iOS → production unit; everything else → Google's test unit
  /// (Android isn't distributed yet and has no AdMob app registered).
  String get bannerUnitId {
    if (!Platform.isIOS) return _androidTestBanner;
    return kReleaseMode ? _iosBanner : _iosTestBanner;
  }

  Future<bool>? _ready;

  /// Starts the SDK once (later calls share the same future). Resolves to
  /// whether ads may be requested. Never throws.
  Future<bool> ensureInitialized() => _ready ??= _init();

  Future<bool> _init() async {
    if (!kAdsEnabled) return false;
    var canRequest = true;
    try {
      canRequest = await _gatherConsent();
    } catch (e) {
      // A broken consent flow must not freeze the app; carry on (the SDK
      // itself still honours whatever consent state UMP recorded).
      debugPrint('[ads] consent error: $e');
    }
    if (!canRequest) return false;
    await _requestTrackingIfUndetermined();
    try {
      await MobileAds.instance.initialize();
      return true;
    } catch (e) {
      debugPrint('[ads] initialize error: $e');
      return false;
    }
  }

  /// UMP: refresh consent info and show the form only where required (EEA/UK
  /// etc.). Times out after 8 s so a slow network can't block the banner.
  Future<bool> _gatherConsent() async {
    final done = Completer<void>();
    ConsentInformation.instance.requestConsentInfoUpdate(
      ConsentRequestParameters(),
      () {
        ConsentForm.loadAndShowConsentFormIfRequired((formError) {
          if (formError != null) {
            debugPrint('[ads] consent form error: ${formError.message}');
          }
          if (!done.isCompleted) done.complete();
        });
      },
      (error) {
        debugPrint('[ads] consent update error: ${error.message}');
        if (!done.isCompleted) done.complete();
      },
    );
    await done.future.timeout(const Duration(seconds: 8), onTimeout: () {});
    return ConsentInformation.instance.canRequestAds();
  }

  /// iOS App Tracking Transparency. Normally the UMP "IDFA explainer" message
  /// already showed it inside the consent flow; this is the fallback when the
  /// status is still undetermined. Declining just means non-personalised ads.
  Future<void> _requestTrackingIfUndetermined() async {
    if (!Platform.isIOS) return;
    try {
      final status = await AppTrackingTransparency.trackingAuthorizationStatus;
      if (status == TrackingStatus.notDetermined) {
        await AppTrackingTransparency.requestTrackingAuthorization();
      }
    } catch (e) {
      debugPrint('[ads] ATT error: $e');
    }
  }

  BannerAd createBanner({
    required VoidCallback onLoaded,
    required VoidCallback onFailed,
  }) {
    return BannerAd(
      adUnitId: bannerUnitId,
      size: AdSize.banner,
      request: const AdRequest(),
      listener: BannerAdListener(
        onAdLoaded: (_) => onLoaded(),
        onAdFailedToLoad: (ad, err) {
          debugPrint('[ads] banner load failed: ${err.message}');
          ad.dispose();
          onFailed();
        },
      ),
    );
  }
}
