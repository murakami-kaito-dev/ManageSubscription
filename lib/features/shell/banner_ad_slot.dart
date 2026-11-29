import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';

import '../../core/theme/app_colors.dart';
import '../../providers/core_providers.dart';
import '../../providers/premium_provider.dart';
import '../../services/ads/ad_service.dart';

/// The fixed bottom banner. Free tier only — premium removes it entirely and
/// never even starts the ad SDK (so premium users see no consent / tracking
/// prompt). The slot only takes up space once a real ad has loaded; while
/// loading or after a failure (e.g. no fill) it collapses to nothing rather
/// than showing an empty gray box, and retries a minute later.
class BannerAdSlot extends ConsumerStatefulWidget {
  const BannerAdSlot({super.key});

  @override
  ConsumerState<BannerAdSlot> createState() => _BannerAdSlotState();
}

class _BannerAdSlotState extends ConsumerState<BannerAdSlot> {
  static const _retryDelay = Duration(seconds: 60);

  BannerAd? _ad;
  bool _loaded = false;
  bool _loading = false;
  Timer? _retry;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) => _load());
  }

  Future<void> _load() async {
    if (!kAdsEnabled || _loading || _ad != null || !mounted) return;
    if (ref.read(premiumProvider)) return;
    _loading = true;
    final ok = await ref.read(adServiceProvider).ensureInitialized();
    // Re-check: the user may have upgraded (or left) while consent was shown.
    if (!ok || !mounted || ref.read(premiumProvider)) {
      _loading = false;
      return;
    }
    final ad = ref.read(adServiceProvider).createBanner(
      onLoaded: () {
        if (mounted) setState(() => _loaded = true);
      },
      onFailed: () {
        _ad = null;
        if (!mounted) return;
        setState(() => _loaded = false);
        _retry?.cancel();
        _retry = Timer(_retryDelay, _load);
      },
    );
    _ad = ad;
    _loading = false;
    await ad.load();
  }

  @override
  void dispose() {
    _retry?.cancel();
    _ad?.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    // Premium lapsed while this screen is alive → start serving.
    ref.listen<bool>(premiumProvider, (prev, isPremium) {
      if (!isPremium) _load();
    });
    final isPremium = ref.watch(premiumProvider);
    // Nothing to show unless a real ad has loaded: no gray placeholder.
    if (isPremium || !_loaded || _ad == null) return const SizedBox.shrink();

    return SafeArea(
      top: false,
      child: Container(
        height: 56,
        width: double.infinity,
        alignment: Alignment.center,
        color: AppColors.canvas,
        child: SizedBox(
          width: _ad!.size.width.toDouble(),
          height: _ad!.size.height.toDouble(),
          child: AdWidget(ad: _ad!),
        ),
      ),
    );
  }
}
