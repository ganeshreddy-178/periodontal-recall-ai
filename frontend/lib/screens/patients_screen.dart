import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:provider/provider.dart';
import '../providers/auth_provider.dart';
import '../providers/patient_provider.dart';
import '../models/patient_model.dart';
import '../services/api_service.dart';
import '../utils/helpers.dart';
import 'patient_form_screen.dart';
import 'image_upload_screen.dart';

class PatientsScreen extends StatefulWidget {
  const PatientsScreen({super.key});

  @override
  State<PatientsScreen> createState() => _PatientsScreenState();
}

class _PatientsScreenState extends State<PatientsScreen> {
  final _searchCtrl = TextEditingController();
  String _query = '';

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      context.read<PatientProvider>().fetchPatients();
    });
  }

  @override
  void dispose() { _searchCtrl.dispose(); super.dispose(); }

  @override
  Widget build(BuildContext context) {
    final pp = context.watch<PatientProvider>();
    return Scaffold(
      key: const Key('patients_screen'),
      appBar: AppBar(
        title: const Text('Patients'),
        bottom: PreferredSize(
          preferredSize: const Size.fromHeight(60),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 0, 16, 10),
            child: TextField(
              key: const Key('patients_search'),
              controller: _searchCtrl,
              decoration: InputDecoration(
                hintText: 'Search patients…',
                prefixIcon: const Icon(Icons.search),
                filled: true,
                fillColor: Colors.white,
                border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(12),
                    borderSide: BorderSide.none),
                suffixIcon: _query.isNotEmpty
                    ? IconButton(
                        icon: const Icon(Icons.clear),
                        onPressed: () {
                          _searchCtrl.clear();
                          setState(() => _query = '');
                          pp.fetchPatients();
                        })
                    : null,
              ),
              onChanged: (v) {
                setState(() => _query = v);
                pp.fetchPatients(q: v);
              },
            ),
          ),
        ),
      ),
      floatingActionButton: FloatingActionButton(
        key: const Key('patients_add_fab'),
        heroTag: 'patients_fab',
        onPressed: () async {
          final ok = await Navigator.push<bool>(context,
              MaterialPageRoute(builder: (_) => const PatientFormScreen()));
          if (ok == true) pp.fetchPatients();
        },
        child: const Icon(Icons.person_add),
      ),
      body: pp.loading && pp.patients.isEmpty
          ? const Center(child: CircularProgressIndicator())
          : pp.patients.isEmpty
              ? const Center(child: Text('No patients found.'))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: pp.patients.length,
                  itemBuilder: (_, i) => _PatientTile(patient: pp.patients[i]),
                ),
    );
  }
}

class _PatientTile extends StatelessWidget {
  final PatientModel patient;
  const _PatientTile({required this.patient});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        leading: CircleAvatar(
          backgroundColor: const Color(0xFF1565C0).withOpacity(0.1),
          child: Text(patient.firstName[0].toUpperCase(),
              style: const TextStyle(color: Color(0xFF1565C0), fontWeight: FontWeight.bold)),
        ),
        title: Text(patient.fullName, style: const TextStyle(fontWeight: FontWeight.w600)),
        subtitle: Text('${capitalize(patient.gender)} · ${patient.age} yrs · ${formatDate(patient.createdAt)}'),
        trailing: PopupMenuButton<String>(
          onSelected: (action) => _handleAction(context, action),
          itemBuilder: (_) => const [
            PopupMenuItem(value: 'scan',   child: Text('New Scan')),
            PopupMenuItem(value: 'edit',   child: Text('Edit')),
            PopupMenuItem(value: 'portal', child: Row(children: [
              Icon(Icons.person_pin, size: 18, color: Color(0xFF3949AB)),
              SizedBox(width: 8),
              Text('Invite to Portal', style: TextStyle(color: Color(0xFF3949AB))),
            ])),
            PopupMenuItem(value: 'delete', child: Text('Delete',
                style: TextStyle(color: Colors.red))),
          ],
        ),
        onTap: () => Navigator.push(context,
            MaterialPageRoute(builder: (_) => ImageUploadScreen(patient: patient))),
      ),
    );
  }

  void _handleAction(BuildContext context, String action) {
    switch (action) {
      case 'scan':
        Navigator.push(context,
            MaterialPageRoute(builder: (_) => ImageUploadScreen(patient: patient)));
        break;
      case 'edit':
        Navigator.push(context,
            MaterialPageRoute(builder: (_) => PatientFormScreen(patient: patient)));
        break;
      case 'portal':
        _inviteToPortal(context);
        break;
      case 'delete':
        _confirmDelete(context);
        break;
    }
  }

  void _inviteToPortal(BuildContext context) {
    final emailCtrl = TextEditingController(text: patient.email ?? '');

    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Row(children: const [
          Icon(Icons.person_pin, color: Color(0xFF3949AB)),
          SizedBox(width: 8),
          Text('Invite to Patient Portal'),
        ]),
        content: Column(mainAxisSize: MainAxisSize.min, children: [
          Text('Create a portal login for ${patient.fullName} so they can view their results and recall dates.',
              style: const TextStyle(fontSize: 13, color: Colors.black54)),
          const SizedBox(height: 16),
          TextField(
            controller: emailCtrl,
            decoration: const InputDecoration(
              labelText: 'Patient Email',
              hintText: 'Enter patient email address',
              prefixIcon: Icon(Icons.email_outlined),
              border: OutlineInputBorder(),
            ),
            keyboardType: TextInputType.emailAddress,
          ),
        ]),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx), child: const Text('Cancel')),
          ElevatedButton.icon(
            icon: const Icon(Icons.send, size: 16),
            label: const Text('Create & Get Credentials'),
            onPressed: () async {
              final email = emailCtrl.text.trim();
              if (email.isEmpty) return;
              Navigator.pop(ctx);

              // Show loading
              if (context.mounted) {
                showDialog(
                  context: context,
                  barrierDismissible: false,
                  builder: (_) => const Center(child: CircularProgressIndicator()),
                );
              }

              try {
                final res = await ApiService.invitePatientPortal(patient.id, email);
                if (context.mounted) Navigator.pop(context); // close loading

                if (context.mounted) {
                  if (res['success'] == true) {
                    final data = res['data'] as Map<String, dynamic>;
                    final cEmail     = data['email']       as String;
                    final cPass      = data['password']    as String? ?? '';
                    final exists     = data['already_exists'] as bool? ?? false;
                    final emailSent  = data['email_sent']  as bool? ?? false;
                    _showCredentialsDialog(context, cEmail, cPass, exists, emailSent);
                  } else {
                    showSnack(context, res['message'] as String? ?? 'Failed.', error: true);
                  }
                }
              } catch (e) {
                if (context.mounted) {
                  Navigator.pop(context);
                  showSnack(context, 'Error: $e', error: true);
                }
              }
            },
          ),
        ],
      ),
    );
  }

  void _showCredentialsDialog(BuildContext context, String email, String password, bool alreadyExists, bool emailSent) {
    showDialog(
      context: context,
      builder: (_) => AlertDialog(
        title: Row(children: [
          const Icon(Icons.check_circle, color: Colors.green),
          const SizedBox(width: 8),
          Text(alreadyExists ? 'Portal Already Exists' : 'Portal Account Created!'),
        ]),
        content: Column(mainAxisSize: MainAxisSize.min, children: [
          if (!alreadyExists)
            const Text(
              'Share these credentials with the patient. They can change their password after first login.',
              style: TextStyle(fontSize: 13, color: Colors.black54),
            ),
          const SizedBox(height: 16),
          // Email sent banner
          if (!alreadyExists)
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
              decoration: BoxDecoration(
                color: emailSent ? Colors.green.shade50 : Colors.orange.shade50,
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: emailSent ? Colors.green.shade200 : Colors.orange.shade200),
              ),
              child: Row(children: [
                Icon(emailSent ? Icons.mark_email_read : Icons.email_outlined,
                    size: 16, color: emailSent ? Colors.green : Colors.orange),
                const SizedBox(width: 8),
                Expanded(child: Text(
                  emailSent
                      ? 'Credentials sent to patient\'s email!'
                      : 'Email could not be sent. Share credentials manually.',
                  style: TextStyle(
                      fontSize: 12,
                      color: emailSent ? Colors.green.shade700 : Colors.orange.shade700),
                )),
              ]),
            ),
          const SizedBox(height: 16),
          // Email row
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: const Color(0xFFF5F7FF),
              borderRadius: BorderRadius.circular(10),
              border: Border.all(color: const Color(0xFFCFD8DC)),
            ),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              const Text('EMAIL', style: TextStyle(fontSize: 10, color: Colors.grey, letterSpacing: 1)),
              const SizedBox(height: 4),
              Row(children: [
                Expanded(child: Text(email, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 15))),
                IconButton(
                  icon: const Icon(Icons.copy, size: 18),
                  tooltip: 'Copy email',
                  onPressed: () => Clipboard.setData(ClipboardData(text: email)),
                  padding: EdgeInsets.zero,
                  constraints: const BoxConstraints(),
                ),
              ]),
            ]),
          ),
          if (password.isNotEmpty) ...[
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(
                color: const Color(0xFFF5F7FF),
                borderRadius: BorderRadius.circular(10),
                border: Border.all(color: const Color(0xFFCFD8DC)),
              ),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                const Text('TEMPORARY PASSWORD', style: TextStyle(fontSize: 10, color: Colors.grey, letterSpacing: 1)),
                const SizedBox(height: 4),
                Row(children: [
                  Expanded(child: Text(password,
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 20, letterSpacing: 4, color: Color(0xFF1A237E)))),
                  IconButton(
                    icon: const Icon(Icons.copy, size: 18),
                    tooltip: 'Copy password',
                    onPressed: () => Clipboard.setData(ClipboardData(text: password)),
                    padding: EdgeInsets.zero,
                    constraints: const BoxConstraints(),
                  ),
                ]),
              ]),
            ),
          ],
          const SizedBox(height: 12),
          Row(children: const [
            Icon(Icons.info_outline, size: 14, color: Colors.orange),
            SizedBox(width: 6),
            Expanded(child: Text('Patient logs in at the same app/website.',
                style: TextStyle(fontSize: 11, color: Colors.orange))),
          ]),
        ]),
        actions: [
          ElevatedButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Done'),
          ),
        ],
      ),
    );
  }

  void _confirmDelete(BuildContext context) {
    // Staff are not allowed to delete patients
    if (context.read<AuthProvider>().isStaff) {
      showSnack(context, 'Staff cannot delete patients.');
      return;
    }

    showDialog(
      context: context,
      builder: (_) => AlertDialog(
        title: const Text('Delete Patient'),
        content: Text('Remove ${patient.fullName}? This cannot be undone.'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context), child: const Text('Cancel')),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: Colors.red),
            onPressed: () async {
              Navigator.pop(context);
              await context.read<PatientProvider>().deletePatient(patient.id);
              if (context.mounted) showSnack(context, 'Patient deleted.');
            },
            child: const Text('Delete'),
          ),
        ],
      ),
    );
  }
}
