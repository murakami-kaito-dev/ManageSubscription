import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:manage_subscription/features/subscription/widgets/quick_add_sheet.dart';
import 'package:manage_subscription/providers/core_providers.dart';
import 'package:manage_subscription/services/catalog/catalog_service.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// クイック追加シートの骨格:
/// - カタログのサービス・固定費がタイルとして並ぶ
/// - 一覧に無いもの向けの「手入力する」導線が必ずある
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  // アセット読み込みは実 I/O なので、テスト本体（FakeAsync）の外で一度だけ行う。
  late CatalogService svc;
  setUpAll(() async {
    SharedPreferences.setMockInitialValues({});
    svc = CatalogService(await SharedPreferences.getInstance());
    await svc.loadLocal();
  });

  testWidgets('タイルと「手入力する」導線が表示される', (tester) async {
    // シート内リストは遅延構築なので、縦長の画面にして全セクションを一度に
    // 可視化する（モーダルシート上のドラッグはシート自体に吸われて不安定なため）。
    tester.view.physicalSize = const Size(400, 3000);
    tester.view.devicePixelRatio = 1.0;
    addTearDown(tester.view.reset);


    await tester.pumpWidget(ProviderScope(
      overrides: [catalogServiceProvider.overrideWithValue(svc)],
      child: MaterialApp(
        home: Builder(
          builder: (context) => Scaffold(
            body: Center(
              child: ElevatedButton(
                onPressed: () => showQuickAddSheet(context),
                child: const Text('open'),
              ),
            ),
          ),
        ),
      ),
    ));

    await tester.tap(find.text('open'));
    await tester.pumpAndSettle();

    expect(find.text('かんたん追加'), findsOneWidget);
    expect(find.text('Netflix'), findsOneWidget);
    expect(find.text('固定費'), findsOneWidget);
    expect(find.text('家賃'), findsOneWidget);
    expect(find.textContaining('手入力する'), findsOneWidget);
  });

  testWidgets('最後までスクロールすると、最後の固定費が「手入力する」に重ならない',
      (tester) async {
    // iPhone 17 相当（402×874pt）。
    tester.view.physicalSize = const Size(1206, 2622);
    tester.view.devicePixelRatio = 3.0;
    addTearDown(tester.view.reset);


    await tester.pumpWidget(ProviderScope(
      overrides: [catalogServiceProvider.overrideWithValue(svc)],
      child: MaterialApp(
        home: Builder(
          builder: (context) => Scaffold(
            body: Center(
              child: ElevatedButton(
                onPressed: () => showQuickAddSheet(context),
                child: const Text('open'),
              ),
            ),
          ),
        ),
      ),
    ));
    await tester.tap(find.text('open'));
    // シートの表示アニメーションだけ進める（タイル画像の読み込み表示が続くため
    // pumpAndSettle は使わない）。
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));

    final list = find
        .descendant(
            of: find.byType(ListView).first, matching: find.byType(Scrollable))
        .first;
    final position = tester.state<ScrollableState>(list).position;
    position.jumpTo(position.maxScrollExtent);
    await tester.pump();
    // 遅延構築で末尾の行が増えると maxScrollExtent が伸びるので、もう一度末尾へ。
    position.jumpTo(position.maxScrollExtent);
    await tester.pump();

    final lastName = svc.catalog.fixedCosts.last.name;
    final lastBottom = tester.getBottomLeft(find.text(lastName)).dy;
    final buttonTop = tester
        .getTopLeft(find
            .ancestor(
                of: find.textContaining('手入力する'),
                matching: find.byType(Positioned))
            .first)
        .dy;
    expect(lastBottom, lessThan(buttonTop));
  });
}
