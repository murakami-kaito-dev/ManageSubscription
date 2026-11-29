import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/features/shell/banner_ad_slot.dart';
import 'package:manage_subscription/providers/core_providers.dart';
import 'package:manage_subscription/providers/premium_provider.dart';
import 'package:manage_subscription/services/ads/ad_service.dart';

/// Records whether the ad SDK was asked to start; never touches the plugin.
class _FakeAdService implements AdService {
  int initCalls = 0;

  @override
  Future<bool> ensureInitialized() async {
    initCalls++;
    return false; // e.g. consent not given → no banner is created
  }

  @override
  dynamic noSuchMethod(Invocation invocation) => super.noSuchMethod(invocation);
}

class _FixedPremium extends PremiumNotifier {
  _FixedPremium(this.value);
  final bool value;
  @override
  bool build() => value;
}

Future<_FakeAdService> _pump(WidgetTester tester, {required bool premium}) async {
  final ads = _FakeAdService();
  await tester.pumpWidget(ProviderScope(
    overrides: [
      adServiceProvider.overrideWithValue(ads),
      premiumProvider.overrideWith(() => _FixedPremium(premium)),
    ],
    child: const MaterialApp(home: Scaffold(bottomNavigationBar: BannerAdSlot())),
  ));
  await tester.pumpAndSettle();
  return ads;
}

void main() {
  testWidgets('premium users never start the ad SDK (no consent / ATT prompt)',
      (tester) async {
    final ads = await _pump(tester, premium: true);
    expect(ads.initCalls, 0);
    expect(find.byType(SizedBox), findsWidgets); // collapsed, no ad box
  });

  testWidgets('free users start the ad SDK once; nothing shown until an ad loads',
      (tester) async {
    final ads = await _pump(tester, premium: false);
    expect(ads.initCalls, 1);
    expect(tester.getSize(find.byType(BannerAdSlot)).height, 0);
  });
}
