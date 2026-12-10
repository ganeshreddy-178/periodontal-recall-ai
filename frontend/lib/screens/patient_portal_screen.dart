import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/auth_provider.dart';
import '../services/api_service.dart';
import '../theme/app_theme.dart';
import 'login_screen.dart';

class PatientPortalScreen extends StatefulWidget {
  const PatientPortalScreen({super.key});

  @override
  State<PatientPortalScreen> createState() => _PatientPortalScreenState();
}

class _PatientPortalScreenState extends State<PatientPortalScreen> {
  int _tab = 0; // 0 = Overview, 1 = Results, 2 = Reminders

  Map<String, dynamic>? _overview;
  List<dynamic> _results   = [];
  List<dynamic> _reminders = [];
  bool _loading = true;
  String? _error;

  @override
  void initState() {
    super.initState();
    _loadAll();
  }

  Future<void> _loadAll() async {
    setState(() { _loading = true; _error = null; });
    try {
      final ov  = await ApiService.getPortalMe();
      final res = await ApiService.getPortalResults();
      final rem = await ApiService.getPortalReminders();
      if (ov['success'] == true) {
        setState(() {
          _overview  = ov['data'] as Map<String, dynamic>?;
          _results   = (res['data']?['results']  as List?) ?? [];
          _reminders = (rem['data']?['reminders'] as List?) ?? [];
        });
      } else {
        setState(() { _error = ov['message'] as String?; });
      }
    } catch (e) {
      setState(() { _error = 'Could not load data. Check your connection.'; });
    }
    setState(() { _loading = false; });
  }

  @override
  Widget build(BuildContext context) {
    final auth = context.watch<AuthProvider>();
    return Scaffold(
      body: Column(children: [
        // ── Header ──────────────────────────────────────────────────
        Container(
          decoration: const BoxDecoration(gradient: AppTheme.gradientPrimary),
          child: SafeArea(
            bottom: false,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(20, 16, 20, 0),
              child: Column(children: [
                Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                  Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text('Welcome back,',
                        style: Theme.of(context).textTheme.bodySmall?.copyWith(
                            color: Colors.white70)),
                    Text(auth.user?.fullName ?? 'Patient',
                        style: Theme.of(context).textTheme.titleLarge?.copyWith(
                            color: Colors.white, fontWeight: FontWeight.bold)),
                  ]),
                  CircleAvatar(
                    backgroundColor: Colors.white24,
                    child: Text(
                      (auth.user?.fullName ?? 'P')[0].toUpperCase(),
                      style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
                    ),
                  ),
                ]),
                const SizedBox(height: 16),
                // Tab bar
                Row(children: [
                  _tabBtn(0, Icons.home_outlined, 'Overview'),
                  _tabBtn(1, Icons.science_outlined, 'Results'),
                  _tabBtn(2, Icons.calendar_today_outlined, 'Recalls'),
                ]),
              ]),
            ),
          ),
        ),

        // ── Body ────────────────────────────────────────────────────
        Expanded(
          child: _loading
              ? const Center(child: CircularProgressIndicator())
              : _error != null
                  ? _errorView()
                  : RefreshIndicator(
                      onRefresh: _loadAll,
                      child: _buildTab(),
                    ),
        ),

        // ── Logout ──────────────────────────────────────────────────
        SafeArea(
          top: false,
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 8),
            child: TextButton.icon(
              icon: const Icon(Icons.logout, size: 18),
              label: const Text('Sign Out'),
              style: TextButton.styleFrom(foregroundColor: Colors.red),
              onPressed: () async {
                await context.read<AuthProvider>().logout();
                if (mounted) {
                  Navigator.of(context).pushReplacement(
                      MaterialPageRoute(builder: (_) => const LoginScreen()));
                }
              },
            ),
          ),
        ),
      ]),
    );
  }

  Widget _tabBtn(int index, IconData icon, String label) {
    final active = _tab == index;
    return Expanded(
      child: GestureDetector(
        onTap: () => setState(() => _tab = index),
        child: Container(
          padding: const EdgeInsets.symmetric(vertical: 10),
          decoration: BoxDecoration(
            border: Border(
              bottom: BorderSide(
                color: active ? Colors.white : Colors.transparent,
                width: 2.5,
              ),
            ),
          ),
          child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
            Icon(icon, size: 16, color: active ? Colors.white : Colors.white54),
            const SizedBox(width: 6),
            Text(label,
                style: TextStyle(
                    color: active ? Colors.white : Colors.white54,
                    fontSize: 13,
                    fontWeight: active ? FontWeight.bold : FontWeight.normal)),
          ]),
        ),
      ),
    );
  }

  Widget _buildTab() {
    switch (_tab) {
      case 0: return _buildOverview();
      case 1: return _buildResults();
      case 2: return _buildReminders();
      default: return _buildOverview();
    }
  }

  // ── Overview ──────────────────────────────────────────────────────
  Widget _buildOverview() {
    final latest = _overview?['latest_result'] as Map<String, dynamic>?;
    final recall = _overview?['next_recall']   as Map<String, dynamic>?;
    final patient = _overview?['patient']      as Map<String, dynamic>?;

    return ListView(padding: const EdgeInsets.all(20), children: [
      // Patient info card
      if (patient != null) _infoCard(patient),
      const SizedBox(height: 16),

      // Latest result card
      _sectionTitle('Latest Diagnosis'),
      const SizedBox(height: 10),
      if (latest != null) _resultCard(latest) else _emptyCard('No assessments yet.'),
      const SizedBox(height: 16),

      // Next recall card
      _sectionTitle('Next Recall Appointment'),
      const SizedBox(height: 10),
      if (recall != null) _recallCard(recall) else _emptyCard('No upcoming recall scheduled.'),
    ]);
  }

  Widget _infoCard(Map<String, dynamic> p) {
    return Card(
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      elevation: 2,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Row(children: [
          CircleAvatar(
            radius: 28,
            backgroundColor: const Color(0xFF3949AB).withAlpha(25),
            child: const Icon(Icons.person, color: Color(0xFF3949AB), size: 28),
          ),
          const SizedBox(width: 16),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(p['full_name'] ?? '', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16)),
            const SizedBox(height: 2),
            Text('Age ${p['age']} · ${(p['gender'] as String?)?.toUpperCase() ?? ''}',
                style: const TextStyle(color: Colors.grey, fontSize: 13)),
          ])),
        ]),
      ),
    );
  }

  // ── Results list ─────────────────────────────────────────────────
  Widget _buildResults() {
    if (_results.isEmpty) {
      return Center(child: _emptyCard('No assessment results yet.\nYour dentist will add them after your visit.'));
    }
    return ListView.builder(
      padding: const EdgeInsets.all(16),
      itemCount: _results.length,
      itemBuilder: (_, i) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: _resultCard(_results[i] as Map<String, dynamic>),
      ),
    );
  }

  Widget _resultCard(Map<String, dynamic> r) {
    final severity = r['final_severity'] as String? ?? 'unknown';
    final rec      = r['recommendations'] as String? ?? '';
    final date     = (r['created_at'] as String? ?? '').split('T').first;
    final minM     = r['recall_interval_min'];
    final maxM     = r['recall_interval_max'];

    return Card(
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      elevation: 2,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
            Text('Assessment', style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15)),
            Text(date, style: const TextStyle(color: Colors.grey, fontSize: 12)),
          ]),
          const SizedBox(height: 12),
          Row(children: [
            _severityBadge(severity),
            const SizedBox(width: 10),
            Text('${severity[0].toUpperCase()}${severity.substring(1)} Periodontitis',
                style: const TextStyle(fontWeight: FontWeight.w600)),
          ]),
          if (minM != null && maxM != null) ...[
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
              decoration: BoxDecoration(
                color: const Color(0xFF3949AB).withAlpha(15),
                borderRadius: BorderRadius.circular(10),
              ),
              child: Row(children: [
                const Icon(Icons.schedule, size: 16, color: Color(0xFF3949AB)),
                const SizedBox(width: 8),
                Text('Recall in $minM–$maxM months',
                    style: const TextStyle(color: Color(0xFF3949AB), fontWeight: FontWeight.w600)),
              ]),
            ),
          ],
          if (rec.isNotEmpty) ...[
            const SizedBox(height: 10),
            Text(rec, style: const TextStyle(color: Colors.black87, fontSize: 13, height: 1.5)),
          ],
        ]),
      ),
    );
  }

  // ── Reminders list ───────────────────────────────────────────────
  Widget _buildReminders() {
    if (_reminders.isEmpty) {
      return Center(child: _emptyCard('No recall appointments scheduled yet.'));
    }
    return ListView.builder(
      padding: const EdgeInsets.all(16),
      itemCount: _reminders.length,
      itemBuilder: (_, i) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: _recallCard(_reminders[i] as Map<String, dynamic>),
      ),
    );
  }

  Widget _recallCard(Map<String, dynamic> r) {
    final dueDate = r['due_date'] as String? ?? '';
    final status  = r['status']   as String? ?? 'pending';
    final notes   = r['notes']    as String? ?? '';

    // Countdown
    String countdown = '';
    if (dueDate.isNotEmpty) {
      try {
        final due  = DateTime.parse(dueDate);
        final diff = due.difference(DateTime.now()).inDays;
        if (diff < 0)       countdown = '${diff.abs()} days overdue';
        else if (diff == 0) countdown = 'Today!';
        else                countdown = 'in $diff days';
      } catch (_) {}
    }

    final statusColor = {
      'pending':      Colors.orange,
      'sent':         Colors.blue,
      'acknowledged': Colors.green,
      'overdue':      Colors.red,
    }[status] ?? Colors.grey;

    return Card(
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      elevation: 2,
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
            const Text('Recall Appointment', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 15)),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
              decoration: BoxDecoration(
                color: statusColor.withAlpha(30),
                borderRadius: BorderRadius.circular(20),
              ),
              child: Text(status.toUpperCase(),
                  style: TextStyle(color: statusColor, fontSize: 11, fontWeight: FontWeight.bold)),
            ),
          ]),
          const SizedBox(height: 12),
          Row(children: [
            const Icon(Icons.calendar_today, color: Color(0xFF3949AB), size: 20),
            const SizedBox(width: 10),
            Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(dueDate, style: const TextStyle(fontWeight: FontWeight.w600, fontSize: 15)),
              if (countdown.isNotEmpty)
                Text(countdown, style: TextStyle(color: statusColor, fontSize: 12)),
            ]),
          ]),
          if (notes.isNotEmpty) ...[
            const Divider(height: 20),
            Text(notes, style: const TextStyle(color: Colors.grey, fontSize: 13)),
          ],
        ]),
      ),
    );
  }

  // ── Helpers ──────────────────────────────────────────────────────
  Widget _sectionTitle(String t) =>
      Text(t, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16));

  Widget _emptyCard(String msg) => Card(
    shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
    child: Padding(
      padding: const EdgeInsets.all(24),
      child: Center(
        child: Text(msg, textAlign: TextAlign.center,
            style: const TextStyle(color: Colors.grey, height: 1.5)),
      ),
    ),
  );

  Widget _errorView() => Center(
    child: Padding(
      padding: const EdgeInsets.all(24),
      child: Column(mainAxisSize: MainAxisSize.min, children: [
        const Icon(Icons.error_outline, color: Colors.red, size: 48),
        const SizedBox(height: 12),
        Text(_error ?? 'Something went wrong.', textAlign: TextAlign.center),
        const SizedBox(height: 16),
        ElevatedButton(onPressed: _loadAll, child: const Text('Retry')),
      ]),
    ),
  );

  Widget _severityBadge(String severity) {
    final colors = {
      'healthy':  Colors.green,
      'mild':     Colors.orange,
      'moderate': Colors.deepOrange,
      'severe':   Colors.red,
    };
    final c = colors[severity.toLowerCase()] ?? Colors.grey;
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
      decoration: BoxDecoration(
        color: c.withAlpha(30),
        borderRadius: BorderRadius.circular(20),
        border: Border.all(color: c.withAlpha(100)),
      ),
      child: Row(mainAxisSize: MainAxisSize.min, children: [
        Icon(Icons.circle, color: c, size: 8),
        const SizedBox(width: 6),
        Text(severity.toUpperCase(), style: TextStyle(color: c, fontSize: 11, fontWeight: FontWeight.bold)),
      ]),
    );
  }
}
