import 'package:flutter/material.dart';

import '../theme/app_spacing.dart';
import '../theme/app_typography.dart';
import 'soft_button.dart';

/// The screen header used across Home / Analytics / Calendar / History: a
/// centered title, an optional left action ([leading]), and the settings gear
/// on the RIGHT ([onSettings]). When [onSettings] is null the right slot shows
/// [trailing] instead (e.g. a close button). [actions] sit just LEFT of the
/// gear (e.g. Home's three-dots menu), like an app bar's action icons.
class SoftHeader extends StatelessWidget {
  const SoftHeader({
    super.key,
    required this.title,
    this.onSettings,
    this.leading,
    this.trailing,
    this.subtitle,
    this.actions = const [],
  });

  final String title;

  /// Renders the settings gear in the RIGHT slot.
  final VoidCallback? onSettings;

  /// Custom left-slot widget (e.g. a back button or a menu action).
  final Widget? leading;

  /// Custom right-slot widget. Ignored when [onSettings] is provided.
  final Widget? trailing;
  final Widget? subtitle;

  /// Extra right-side icons placed to the left of the gear / [trailing].
  final List<Widget> actions;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.fromLTRB(
          AppSpacing.lg, AppSpacing.sm, AppSpacing.lg, AppSpacing.sm),
      child: Column(
        children: [
          SizedBox(
            height: 48,
            child: actions.isEmpty ? _centered() : _withActions(),
          ),
          if (subtitle != null) ...[const Gap(AppSpacing.xs), subtitle!],
        ],
      ),
    );
  }

  Widget get _right => onSettings != null
      ? SoftIconButton(icon: Icons.settings_rounded, onTap: onSettings)
      : (trailing ?? const SizedBox(width: 44));

  Text get _title =>
      Text(title, style: AppType.display(20, weight: FontWeight.w800));

  /// Default: title centred on the screen, one slot on each side.
  Widget _centered() => Stack(
        alignment: Alignment.center,
        children: [
          Align(
            alignment: Alignment.centerLeft,
            child: leading ?? const SizedBox(width: 44),
          ),
          _title,
          Align(alignment: Alignment.centerRight, child: _right),
        ],
      );

  /// With [actions] the right side is wider than the left, so a screen-centred
  /// title would run under the icons. Centre it in the space between instead,
  /// shrinking only if a narrow screen leaves no room.
  Widget _withActions() => Row(
        children: [
          leading ?? const SizedBox(width: 44),
          Expanded(
            child: Center(
              child: FittedBox(fit: BoxFit.scaleDown, child: _title),
            ),
          ),
          for (final a in actions) ...[a, const Gap(AppSpacing.sm)],
          _right,
        ],
      );
}
