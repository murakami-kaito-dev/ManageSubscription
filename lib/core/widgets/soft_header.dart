import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../theme/app_spacing.dart';
import '../theme/app_typography.dart';
import 'soft_button.dart';

/// The screen header used across Home / Analytics / Calendar / History: a
/// centered title, an optional left action ([leading]), and the settings gear
/// on the RIGHT ([onSettings]). When [onSettings] is null the right slot shows
/// [trailing] instead (e.g. a close button, or Home's capsule holding the menu
/// and the gear).
///
/// The title is centred on the SCREEN and the two slots are laid over it, so a
/// wide [trailing] (Home's capsule) would run under it. [LayoutBuilder] keeps
/// the screen-centred title while it fits and only then falls back to centring
/// it in the gap between the slots — the title drifts left on narrow phones
/// rather than colliding.
class SoftHeader extends StatelessWidget {
  const SoftHeader({
    super.key,
    required this.title,
    this.onSettings,
    this.leading,
    this.trailing,
    this.subtitle,
  });

  final String title;

  /// Renders the settings gear in the RIGHT slot.
  final VoidCallback? onSettings;

  /// Custom left-slot widget (e.g. a back button or a menu action).
  final Widget? leading;

  /// Custom right-slot widget. Ignored when [onSettings] is provided.
  final Widget? trailing;
  final Widget? subtitle;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(
          AppSpacing.lg, AppSpacing.sm, AppSpacing.lg, AppSpacing.sm),
      child: Column(
        children: [
          SizedBox(height: 48, child: _bar()),
          if (subtitle != null) ...[const Gap(AppSpacing.xs), subtitle!],
        ],
      ),
    );
  }

  Widget get _right => onSettings != null
      ? SoftIconButton(icon: Icons.settings_rounded, onTap: onSettings)
      : (trailing ?? const SizedBox(width: 44));

  Widget get _title => Text(title,
      maxLines: 1,
      overflow: TextOverflow.ellipsis,
      style: AppType.display(20, weight: FontWeight.w800));

  Widget _bar() => CustomMultiChildLayout(
        delegate: _HeaderLayout(),
        children: [
          LayoutId(
              id: _Slot.leading, child: leading ?? const SizedBox(width: 44)),
          LayoutId(id: _Slot.title, child: _title),
          LayoutId(id: _Slot.trailing, child: _right),
        ],
      );
}

enum _Slot { leading, title, trailing }

/// Lays out the header: both slots at their natural size, the title centred on
/// the bar and pushed only as far as it must be to clear them.
class _HeaderLayout extends MultiChildLayoutDelegate {
  @override
  void performLayout(Size size) {
    final left = layoutChild(_Slot.leading, BoxConstraints.loose(size));
    final right = layoutChild(_Slot.trailing, BoxConstraints.loose(size));
    positionChild(_Slot.leading, Offset(0, (size.height - left.height) / 2));
    positionChild(_Slot.trailing,
        Offset(size.width - right.width, (size.height - right.height) / 2));

    // The title may use everything between the two slots; it ellipsises if even
    // that is too little.
    final gap = math.max(0.0, size.width - left.width - right.width);
    final title = layoutChild(
        _Slot.title, BoxConstraints(maxWidth: gap, maxHeight: size.height));

    // Centre on the bar, then slide right/left just enough to clear a slot.
    var x = (size.width - title.width) / 2;
    x = math.max(x, left.width);
    x = math.min(x, size.width - right.width - title.width);
    positionChild(_Slot.title, Offset(x, (size.height - title.height) / 2));
  }

  @override
  bool shouldRelayout(_HeaderLayout oldDelegate) => false;
}
