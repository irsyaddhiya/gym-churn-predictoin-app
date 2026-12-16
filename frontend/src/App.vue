<script setup>
import { ref, computed } from "vue";

const API_URL = "http://127.0.0.1:8000/api/predict-churn";

const form = ref({
  name: "",
  age: 28,
  gender: "Male",
  membership_type: "Monthly",
  join_date: "2025-01-15",
  last_visit_date: "2026-10-01",
  favorite_exercise: "Bench Press",
  avg_workout_duration_min: 40,
  avg_calories_burned: 250,
  total_weight_lifted_kg: 3200,
  visits_per_month: 4,
});

const members = ref([
  {
    id: 1,
    name: "Ubaidullah",
    membership_type: "Quarterly",
    visits_per_month: 4,
    days_since_last_visit: 45,
    churn_percentage: 84.0,
    risk_category: "Tinggi",
    triggers: ["Visits_Per_Month rendah (4x/bulan)", "Jarak Last_Visit_Date lama (45 hari)"],
    promo_sent: false,
  },
  {
    id: 2,
    name: "Shanza",
    membership_type: "Monthly",
    visits_per_month: 11,
    days_since_last_visit: 18,
    churn_percentage: 48.0,
    risk_category: "Sedang",
    triggers: ["Durasi latihan singkat (37 menit)"],
    promo_sent: false,
  },
  {
    id: 3,
    name: "Mansoor Ahmed",
    membership_type: "Monthly",
    visits_per_month: 24,
    days_since_last_visit: 2,
    churn_percentage: 12.0,
    risk_category: "Rendah",
    triggers: ["Aktivitas latihan relatif stabil"],
    promo_sent: false,
  },
]);

const riskFilter = ref("Semua");
const isLoading = ref(false);
const errorMsg = ref("");
const promoNotification = ref("");

const filteredMembers = computed(() => {
  if (riskFilter.value === "Semua") return members.value;
  return members.value.filter((m) => m.risk_category === riskFilter.value);
});

const highRiskCount = computed(
  () => members.value.filter((m) => m.risk_category === "Tinggi").length
);

async function predictMember() {
  isLoading.value = true;
  errorMsg.value = "";
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...form.value,
        name: form.value.name.trim() || "Anggota Baru",
      }),
    });

    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "Gagal memproses prediksi.");

    members.value.unshift({
      id: Date.now(),
      name: data.name,
      membership_type: form.value.membership_type,
      visits_per_month: form.value.visits_per_month,
      days_since_last_visit: data.days_since_last_visit,
      churn_percentage: data.churn_percentage,
      risk_category: data.risk_category,
      triggers: data.triggers,
      promo_sent: false,
    });

    form.value.name = "";
  } catch (err) {
    errorMsg.value = err.message;
  } finally {
    isLoading.value = false;
  }
}

function sendPromo(member) {
  member.promo_sent = true;
  promoNotification.value = `Penawaran promo retensi (Diskon 20% + Free PT Session) berhasil dikirim ke ${member.name}.`;
  setTimeout(() => {
    promoNotification.value = "";
  }, 4000);
}

function deleteMember(id) {
  members.value = members.value.filter((m) => m.id !== id);
}

function clearHistory() {
  members.value = [];
}
</script>

<template>
  <div class="container">
    <header class="header">
      <div>
        <h1>Dashboard Manajemen Gym & Prediksi Churn</h1>
        <p>Monitoring risiko berhenti anggota & aksi retensi Customer Relations</p>
      </div>
      <div class="kpi-box">
        <span>Risiko Tinggi</span>
        <strong>{{ highRiskCount }} Anggota</strong>
      </div>
    </header>

    <div v-if="promoNotification" class="toast">{{ promoNotification }}</div>

    <div class="grid">
      <!-- Form Input Prediksi -->
      <section class="card">
        <h2>Cek Risiko Churn Anggota</h2>
        <form @submit.prevent="predictMember" class="form-grid">
          <label>
            Nama Anggota
            <input v-model="form.name" type="text" placeholder="Contoh: Budi Santoso" />
          </label>
          <label>
            Usia (Age)
            <input v-model.number="form.age" type="number" min="15" max="90" required />
          </label>
          <label>
            Gender
            <select v-model="form.gender">
              <option value="Male">Male</option>
              <option value="Female">Female</option>
            </select>
          </label>
          <label>
            Tipe Membership
            <select v-model="form.membership_type">
              <option value="Monthly">Monthly</option>
              <option value="Quarterly">Quarterly</option>
              <option value="Annual">Annual</option>
            </select>
          </label>
          <label>
            Tanggal Gabung (Join_Date)
            <input v-model="form.join_date" type="date" required />
          </label>
          <label>
            Kunjungan Terakhir (Last_Visit_Date)
            <input v-model="form.last_visit_date" type="date" required />
          </label>
          <label>
            Latihan Favorit
            <select v-model="form.favorite_exercise">
              <option value="Pull-ups">Pull-ups</option>
              <option value="Squats">Squats</option>
              <option value="Bench Press">Bench Press</option>
              <option value="Deadlift">Deadlift</option>
              <option value="Treadmill">Treadmill</option>
            </select>
          </label>
          <label>
            Kunjungan / Bulan (Visits_Per_Month)
            <input v-model.number="form.visits_per_month" type="number" min="0" required />
          </label>
          <label>
            Rata-rata Durasi (Menit)
            <input v-model.number="form.avg_workout_duration_min" type="number" min="1" required />
          </label>
          <label>
            Rata-rata Kalori Terbakar
            <input v-model.number="form.avg_calories_burned" type="number" min="0" required />
          </label>
          <label class="full-width">
            Total Beban Diangkat (kg)
            <input v-model.number="form.total_weight_lifted_kg" type="number" min="0" required />
          </label>

          <p v-if="errorMsg" class="error full-width">{{ errorMsg }}</p>

          <button type="submit" class="btn-primary full-width" :disabled="isLoading">
            {{ isLoading ? "Memprediksi..." : "Prediksi Risiko Churn" }}
          </button>
        </form>
      </section>

      <!-- Tabel Monitoring -->
      <section class="card">
        <div class="table-header">
          <h2>Daftar Monitoring Anggota</h2>
          <div class="table-actions">
            <select v-model="riskFilter">
              <option value="Semua">Semua Risiko</option>
              <option value="Tinggi">Risiko Tinggi</option>
              <option value="Sedang">Risiko Sedang</option>
              <option value="Rendah">Risiko Rendah</option>
            </select>
            <button
              v-if="members.length > 0"
              class="btn-clear"
              @click="clearHistory"
            >
              Hapus Semua
            </button>
          </div>
        </div>

        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Nama</th>
                <th>Probabilitas</th>
                <th>Risiko</th>
                <th>Faktor Pemicu</th>
                <th>Aksi Retensi</th>
              </tr>
            </thead>
            <tbody>
              <tr v-if="filteredMembers.length === 0">
                <td colspan="5" class="empty-state">
                  Belum ada riwayat prediksi yang ditampilkan.
                </td>
              </tr>
              <tr v-for="m in filteredMembers" :key="m.id">
                <td>
                  <strong>{{ m.name }}</strong>
                  <div class="sub">{{ m.membership_type }} • {{ m.visits_per_month }}x/bln</div>
                </td>
                <td>{{ m.churn_percentage }}%</td>
                <td>
                  <span :class="['badge', m.risk_category.toLowerCase()]">
                    {{ m.risk_category }}
                  </span>
                </td>
                <td>
                  <ul class="triggers">
                    <li v-for="(t, i) in m.triggers" :key="i">{{ t }}</li>
                  </ul>
                </td>
                <td>
                  <div class="row-actions">
                    <button
                      class="btn-promo"
                      :disabled="m.promo_sent"
                      @click="sendPromo(m)"
                    >
                      {{ m.promo_sent ? "Promo Terkirim" : "Kirim Promo Retensi" }}
                    </button>
                    <button
                      class="btn-delete"
                      @click="deleteMember(m.id)"
                    >
                      Hapus
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
  font-family: system-ui, -apple-system, sans-serif;
  color: #1e293b;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
  background: #1e293b;
  color: #fff;
  padding: 20px 24px;
  border-radius: 12px;
}
.header h1 { margin: 0 0 4px; font-size: 22px; }
.header p { margin: 0; color: #cbd5e1; font-size: 14px; }
.kpi-box {
  background: #dc2626;
  padding: 10px 16px;
  border-radius: 8px;
  text-align: center;
}
.kpi-box span { display: block; font-size: 12px; }
.kpi-box strong { font-size: 18px; }
.toast {
  background: #dcfce7;
  color: #166534;
  padding: 12px 16px;
  border-radius: 8px;
  margin-bottom: 16px;
  font-weight: 500;
}
.grid {
  display: grid;
  grid-template-columns: 380px 1fr;
  gap: 20px;
}
@media (max-width: 900px) {
  .grid { grid-template-columns: 1fr; }
}
.card {
  background: #fff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 20px;
}
.card h2 { margin: 0 0 16px; font-size: 17px; }
.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.form-grid label {
  display: flex;
  flex-direction: column;
  font-size: 12px;
  font-weight: 600;
  gap: 4px;
}
.form-grid input, .form-grid select {
  padding: 8px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  font-size: 13px;
}
.full-width { grid-column: 1 / -1; }
.btn-primary {
  background: #2563eb;
  color: #fff;
  border: none;
  padding: 10px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
}
.btn-primary:disabled { opacity: 0.6; cursor: not-allowed; }
.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  gap: 12px;
}
.table-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}
.table-actions select {
  padding: 6px 10px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  font-size: 13px;
}
.btn-clear {
  background: #fee2e2;
  color: #b91c1c;
  border: 1px solid #fecaca;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
}
.btn-clear:hover { background: #fecaca; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: 13px; }
th, td { padding: 10px; border-bottom: 1px solid #e2e8f0; text-align: left; vertical-align: top; }
.sub { font-size: 11px; color: #64748b; }
.triggers { margin: 0; padding-left: 16px; font-size: 12px; color: #475569; }
.badge {
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 600;
}
.badge.tinggi { background: #fee2e2; color: #b91c1c; }
.badge.sedang { background: #fef3c7; color: #b45309; }
.badge.rendah { background: #dcfce7; color: #15803d; }
.row-actions {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.btn-promo {
  background: #0f172a;
  color: #fff;
  border: none;
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 12px;
  cursor: pointer;
}
.btn-promo:disabled { background: #94a3b8; cursor: default; }
.btn-delete {
  background: #fff;
  color: #dc2626;
  border: 1px solid #fca5a5;
  padding: 5px 10px;
  border-radius: 6px;
  font-size: 12px;
  cursor: pointer;
}
.btn-delete:hover { background: #fee2e2; }
.empty-state {
  text-align: center;
  color: #64748b;
  padding: 24px 10px;
}
.error { color: #dc2626; font-size: 12px; margin: 0; }
</style>