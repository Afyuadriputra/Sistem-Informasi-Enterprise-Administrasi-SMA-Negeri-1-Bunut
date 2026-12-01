/**
 * SISTEM INFORMASI ENTERPRISE ADMINISTRASI SMA NEGERI 1 BUNUT
 * MASTER SCREENSHOT AUTOMATION & THESIS VISUAL INVENTORY RUNNER
 *
 * Automatically captures all roles, routes, modals, states, responsive views,
 * and end-to-end workflows against the live running application.
 */

const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

// Resolve playwright from frontend node_modules
const frontendDir = path.resolve(__dirname, '../../../../frontend');
const playwrightPath = path.resolve(frontendDir, 'node_modules/playwright');
const { chromium } = require(playwrightPath);

const BASE_URL = process.env.BASE_URL || 'http://localhost:3000';
const OUTPUT_ROOT = path.resolve(__dirname, '..');

const VIEWPORTS = {
  desktop: { width: 1920, height: 1080, deviceScaleFactor: 2 },
  laptop: { width: 1440, height: 900, deviceScaleFactor: 2 },
  tablet: { width: 768, height: 1024, deviceScaleFactor: 2 },
  mobile: { width: 390, height: 844, deviceScaleFactor: 2 },
};

const ACCOUNTS = {
  admin: { username: 'admin', password: 'Password123!', role: 'Administrator' },
  guru: { username: 'guru', password: 'Password123!', role: 'Guru' },
  wali_kelas: { username: 'wali_kelas', password: 'Password123!', role: 'Wali Kelas' },
  kesiswaan: { username: 'kesiswaan', password: 'Password123!', role: 'Kesiswaan' },
  tata_usaha: { username: 'tata_usaha', password: 'Password123!', role: 'Tata Usaha' },
  pimpinan: { username: 'kepsek', password: 'Password123!', role: 'Pimpinan' },
};

const manifest = [];
let screenshotCounter = 1;

function getCommitSha() {
  return '32c8f0aa7440a8e587dd137b6f43d9fd93c08dc3';
}

function computeSha256(filePath) {
  const buffer = fs.readFileSync(filePath);
  return crypto.createHash('sha256').update(buffer).digest('hex');
}

async function waitForAppReady(page) {
  try {
    await page.waitForLoadState('networkidle', { timeout: 7000 });
  } catch (e) {}
  await page.waitForTimeout(600);
}

async function navigateSPA(page, targetUrl) {
  const currentUrl = page.url();
  if (currentUrl.endsWith(targetUrl)) return;

  const result = await page.evaluate((url) => {
    const link = document.querySelector('nav a[href]') || document.querySelector('a');
    if (!link) return false;
    const fiberKey = Object.keys(link).find(k => k.startsWith('__reactFiber$'));
    if (!fiberKey) return false;
    let f = link[fiberKey];
    while (f) {
      if (f.memoizedProps && f.memoizedProps.navigator) {
        if (typeof f.memoizedProps.navigator.push === 'function') {
          f.memoizedProps.navigator.push(url);
          return true;
        }
        if (typeof f.memoizedProps.navigator.navigate === 'function') {
          f.memoizedProps.navigator.navigate(url);
          return true;
        }
      }
      f = f.return;
    }
    return false;
  }, targetUrl);

  if (!result) {
    const navLink = page.locator(`a[href="${targetUrl}"]`).first();
    if (await navLink.count() > 0) {
      await navLink.click();
    }
  }
  await waitForAppReady(page);
}

async function recordScreenshot(page, {
  category,
  role,
  module,
  pageName,
  route,
  routeComponent,
  state,
  viewportName = 'desktop',
  captureType = 'viewport',
  locator = null,
  captionId = null,
  captionText = '',
  apiDependency = '',
  customFilename = null,
}) {
  const vp = VIEWPORTS[viewportName];
  const idStr = `SCR-${String(screenshotCounter++).padStart(3, '0')}`;
  const figId = captionId || `FIG-${String(screenshotCounter - 1).padStart(3, '0')}`;

  const roleSlug = role.toLowerCase().replace(/\s+/g, '-');
  const modSlug = module.toLowerCase().replace(/\s+/g, '-');
  const pageSlug = pageName.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
  const stateSlug = state.toLowerCase().replace(/[^a-z0-9]+/g, '-');

  const filename = customFilename || `${roleSlug}__${modSlug}__${pageSlug}__${stateSlug}__${viewportName}.png`;
  const relativeDir = category;
  const fullDir = path.join(OUTPUT_ROOT, relativeDir);
  fs.mkdirSync(fullDir, { recursive: true });

  const fullPath = path.join(fullDir, filename);
  const relPath = path.relative(OUTPUT_ROOT, fullPath).replace(/\\/g, '/');

  if (locator) {
    await locator.screenshot({ path: fullPath });
  } else {
    await page.screenshot({ path: fullPath, fullPage: captureType === 'fullpage' });
  }

  const stat = fs.statSync(fullPath);
  const sha = computeSha256(fullPath);

  const entry = {
    screenshot_id: idStr,
    filename,
    relative_path: relPath,
    role,
    module,
    page: pageName,
    route,
    route_component: routeComponent,
    state,
    viewport: viewportName,
    viewport_width: vp.width,
    viewport_height: vp.height,
    device_scale_factor: vp.deviceScaleFactor,
    capture_type: captureType,
    data_classification: 'synthetic_or_authorized',
    capture_status: 'CAPTURED',
    captured_at: new Date().toISOString(),
    source_commit: getCommitSha(),
    caption_id: figId,
    caption_id_text: captionText || `Tampilan ${pageName} (${state})`,
    api_dependency: apiDependency,
    file_size_bytes: stat.size,
    sha256: sha,
  };

  manifest.push(entry);
  console.log(`[${idStr}] Captured: ${relPath} (${stat.size} bytes)`);
  return entry;
}

async function loginUser(page, creds) {
  await page.goto(`${BASE_URL}/login`);
  await waitForAppReady(page);
  await page.fill('#username', creds.username);
  await page.fill('#password', creds.password);
  await page.click('button[type="submit"]');
  await page.waitForURL('**/dashboard');
  await waitForAppReady(page);
}

async function run() {
  console.log('=== STARTING MASTER SYSTEM SCREENSHOT CAPTURE ===');
  console.log(`Base URL: ${BASE_URL}`);
  console.log(`Output Directory: ${OUTPUT_ROOT}`);

  const browser = await chromium.launch({
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox', '--font-render-hinting=medium'],
  });

  // -------------------------------------------------------------
  // PHASE 4 — PUBLIC SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 4: Public Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();

    // 1. Clean Login Page
    await page.goto(`${BASE_URL}/login`);
    await waitForAppReady(page);
    await recordScreenshot(page, {
      category: '01_PUBLIC',
      role: 'Public',
      module: 'Autentikasi',
      pageName: 'Halaman Masuk Sistem',
      route: '/login',
      routeComponent: 'LoginPage',
      state: 'default',
      captionText: 'Halaman Masuk Utama Sistem Informasi Enterprise SMA Negeri 1 Bunut',
      apiDependency: 'POST /api/auth/login',
    });

    // 2. Login Form Validation Error
    await page.click('button[type="submit"]');
    await page.waitForTimeout(400);
    await recordScreenshot(page, {
      category: '01_PUBLIC',
      role: 'Public',
      module: 'Autentikasi',
      pageName: 'Validasi Form Masuk',
      route: '/login',
      routeComponent: 'LoginPage',
      state: 'validation-error',
      captionText: 'State Validasi Input Formulir Masuk Pengguna',
    });

    // 3. 404 Public / Not Found
    // When accessing an unregistered route as unauthenticated, it redirects to /login.
    // Let's also capture responsive login views
    for (const vpName of ['laptop', 'tablet', 'mobile']) {
      await page.setViewportSize({ width: VIEWPORTS[vpName].width, height: VIEWPORTS[vpName].height });
      await page.goto(`${BASE_URL}/login`);
      await waitForAppReady(page);
      await recordScreenshot(page, {
        category: '01_PUBLIC',
        role: 'Public',
        module: 'Autentikasi',
        pageName: 'Halaman Masuk Sistem',
        route: '/login',
        routeComponent: 'LoginPage',
        state: 'default',
        viewportName: vpName,
        captionText: `Halaman Masuk Responsif (${vpName})`,
      });
    }

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 5 — ADMINISTRATOR SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 5: Administrator Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.admin);

    // 1. Admin Dashboard
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Dashboard',
      pageName: 'Dashboard Administrator',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Utama Administrator dengan Ringkasan Metrik Sekolah',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Accounts List
    await navigateSPA(page, '/accounts');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Manajemen Akun',
      pageName: 'Daftar Akun Pengguna',
      route: '/accounts',
      routeComponent: 'AccountManagementPage',
      state: 'default',
      captionText: 'Daftar Pengelolaan Akun dan Peran Pengguna Sistem',
      apiDependency: 'GET /api/accounts/users',
    });

    // 3. Add Account Modal
    const tambahAkunBtn = page.getByRole('button', { name: /Tambah Akun/i }).first();
    if (await tambahAkunBtn.count() > 0) {
      await tambahAkunBtn.click();
      await page.waitForTimeout(500);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Manajemen Akun',
        pageName: 'Form Tambah Akun Pengguna',
        route: '/accounts',
        routeComponent: 'AccountManagementPage',
        state: 'modal',
        captionText: 'Dialog Formulir Pembuatan Akun Pengguna Baru',
      });
      // Close modal by pressing Escape
      await page.keyboard.press('Escape');
      await page.waitForTimeout(400);
    }

    // 4. Students List (Master Data)
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Data Master',
      pageName: 'Data Induk Siswa',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'default',
      captionText: 'Tabel Master Data Induk Siswa SMA Negeri 1 Bunut',
      apiDependency: 'GET /api/master/students',
    });

    // 5. Add Student Modal
    const tambahSiswaBtn = page.getByRole('button', { name: /Tambah Siswa/i }).first();
    if (await tambahSiswaBtn.count() > 0) {
      await tambahSiswaBtn.click();
      await page.waitForTimeout(500);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Data Master',
        pageName: 'Form Tambah Siswa',
        route: '/students',
        routeComponent: 'StudentListPage',
        state: 'modal',
        captionText: 'Dialog Formulir Pendaftaran Data Siswa Baru',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(400);
    }

    // 6. Academic Master (Tabs: Years, Classes, Employees, Services)
    await navigateSPA(page, '/academic');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Data Master',
      pageName: 'Data Akademik Tahun Ajaran',
      route: '/academic',
      routeComponent: 'AcademicMasterPage',
      state: 'default',
      captionText: 'Master Data Akademik — Tab Tahun Ajaran Aktif',
      apiDependency: 'GET /api/master/academic-years',
    });

    // Classes tab
    const tabClasses = page.getByRole('button', { name: /Rombongan Belajar/i }).first();
    if (await tabClasses.count() > 0) {
      await tabClasses.click();
      await waitForAppReady(page);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Data Master',
        pageName: 'Data Akademik Rombongan Belajar',
        route: '/academic',
        routeComponent: 'AcademicMasterPage',
        state: 'classes-tab',
        captionText: 'Master Data Akademik — Tab Rombongan Belajar (Kelas)',
        apiDependency: 'GET /api/master/classes',
      });
    }

    // Employees tab
    const tabEmployees = page.getByRole('button', { name: /Guru & Tenaga Kependidikan/i }).first();
    if (await tabEmployees.count() > 0) {
      await tabEmployees.click();
      await waitForAppReady(page);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Data Master',
        pageName: 'Data Guru dan Tenaga Kependidikan',
        route: '/academic',
        routeComponent: 'AcademicMasterPage',
        state: 'employees-tab',
        captionText: 'Master Data Akademik — Tab Data Guru dan Pegawai',
        apiDependency: 'GET /api/master/employees',
      });
    }

    // Services tab
    const tabServices = page.getByRole('button', { name: /Layanan Persuratan/i }).first();
    if (await tabServices.count() > 0) {
      await tabServices.click();
      await waitForAppReady(page);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Data Master',
        pageName: 'Data Layanan Persuratan',
        route: '/academic',
        routeComponent: 'AcademicMasterPage',
        state: 'services-tab',
        captionText: 'Master Data Akademik — Tab Konfigurasi Layanan Persuratan TU',
        apiDependency: 'GET /api/administration/services',
      });
    }

    // 7. Assignments Page (Enrollments & Teacher Assignments)
    await navigateSPA(page, '/assignments');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Data Master',
      pageName: 'Penempatan Rombel Siswa',
      route: '/assignments',
      routeComponent: 'AssignmentsPage',
      state: 'enrollments-tab',
      captionText: 'Pengelolaan Penempatan Rombongan Belajar Siswa (Enrollment)',
      apiDependency: 'GET /api/master/enrollments',
    });

    const tabTeacherAssign = page.getByRole('button', { name: /Penugasan Guru/i }).first();
    if (await tabTeacherAssign.count() > 0) {
      await tabTeacherAssign.click();
      await waitForAppReady(page);
      await recordScreenshot(page, {
        category: '02_ADMINISTRATOR',
        role: 'Administrator',
        module: 'Data Master',
        pageName: 'Penugasan Guru dan Wali Kelas',
        route: '/assignments',
        routeComponent: 'AssignmentsPage',
        state: 'teachers-tab',
        captionText: 'Pengelolaan Penugasan Mengajar dan Wali Kelas',
        apiDependency: 'GET /api/master/class-assignments',
      });
    }

    // 8. Audit Logs
    await navigateSPA(page, '/audit-logs');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Audit & Keamanan',
      pageName: 'Log Jejak Audit Sistem',
      route: '/audit-logs',
      routeComponent: 'AuditLogsPage',
      state: 'default',
      captionText: 'Log Audit Trail Aktivitas Keamanan dan Mutasi Data Sistem',
      apiDependency: 'GET /api/audit-logs',
    });

    // 9. Profile Page
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '02_ADMINISTRATOR',
      role: 'Administrator',
      module: 'Profil',
      pageName: 'Profil Pengguna Administrator',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Halaman Profil dan Konteks Sesi Pengguna Administrator',
      apiDependency: 'GET /api/auth/me',
    });

    // 10. Authenticated 404 (Halaman Tidak Ditemukan)
    await navigateSPA(page, '/non-existent-page-404');
    await recordScreenshot(page, {
      category: '11_ERROR_AND_EMPTY_STATES',
      role: 'Administrator',
      module: 'Error',
      pageName: 'Halaman Tidak Ditemukan (404)',
      route: '/non-existent-page-404',
      routeComponent: 'NotFoundPage',
      state: 'default',
      captionText: 'Tampilan Antarmuka Halaman Tidak Ditemukan (HTTP 404)',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 6 — GURU SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 6: Guru Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.guru);

    // 1. Guru Dashboard
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Dashboard',
      pageName: 'Dashboard Guru',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Utama Guru Pengampu Mata Pelajaran',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Guru Students List
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Data Master',
      pageName: 'Daftar Siswa',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'default',
      captionText: 'Daftar Siswa dalam Kewenangan Akses Guru',
      apiDependency: 'GET /api/master/students',
    });

    // 3. Record Attendance (Default Class Selection)
    await navigateSPA(page, '/attendance/record');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Presensi',
      pageName: 'Pencatatan Kehadiran Kelas',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'default',
      captionText: 'Formulir Pemilihan Kelas dan Tanggal Presensi Harian',
      apiDependency: 'GET /api/attendance/classes',
    });

    // Select class from dropdown if available
    const classSelect = page.locator('select').first();
    if (await classSelect.count() > 0) {
      const options = await classSelect.locator('option').all();
      if (options.length > 1) {
        const val = await options[1].getAttribute('value');
        if (val) {
          await classSelect.selectOption(val);
          await waitForAppReady(page);
          await recordScreenshot(page, {
            category: '03_GURU',
            role: 'Guru',
            module: 'Presensi',
            pageName: 'Roster Presensi Siswa',
            route: '/attendance/record',
            routeComponent: 'RecordAttendancePage',
            state: 'roster-loaded',
            captionText: 'Daftar Roster Siswa Siap Dilakukan Pengisian Presensi',
            apiDependency: 'GET /api/attendance/roster',
          });

          // Click "Tandai Semua Hadir"
          const markAllBtn = page.getByRole('button', { name: /Tandai Semua Hadir/i }).first();
          if (await markAllBtn.count() > 0) {
            await markAllBtn.click();
            await page.waitForTimeout(400);
            await recordScreenshot(page, {
              category: '03_GURU',
              role: 'Guru',
              module: 'Presensi',
              pageName: 'Presensi Terisi Massal',
              route: '/attendance/record',
              routeComponent: 'RecordAttendancePage',
              state: 'marked-all',
              captionText: 'Keadaan Formulir Setelah Aksi Pintas Tandai Semua Hadir',
            });
          }
        }
      }
    }

    // 4. Attendance Recap
    await navigateSPA(page, '/attendance/recap');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Presensi',
      pageName: 'Rekapitulasi Kehadiran Siswa',
      route: '/attendance/recap',
      routeComponent: 'AttendanceRecapPage',
      state: 'default',
      captionText: 'Tabel Rekapitulasi Presensi Kehadiran Siswa Berkala',
      apiDependency: 'GET /api/attendance/recap',
    });

    // 5. Student Cases (Guru View)
    await navigateSPA(page, '/cases');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Kesiswaan',
      pageName: 'Daftar Kasus Kesiswaan',
      route: '/cases',
      routeComponent: 'CaseListPage',
      state: 'default',
      captionText: 'Daftar Kasus Kesiswaan yang Terbuka untuk Guru',
      apiDependency: 'GET /api/student-affairs/cases',
    });

    // 6. Reports (Guru View)
    await navigateSPA(page, '/reports');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Pelaporan',
      pageName: 'Laporan Presensi dan Akademik',
      route: '/reports',
      routeComponent: 'ReportsPage',
      state: 'default',
      captionText: 'Laporan dan Rekapitulasi Kehadiran Tingkat Sekolah',
      apiDependency: 'GET /api/reports/attendance',
    });

    // 7. Guru Profile
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '03_GURU',
      role: 'Guru',
      module: 'Profil',
      pageName: 'Profil Guru',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Profil Guru dan Daftar Kelas Penugasan Mengajar',
      apiDependency: 'GET /api/auth/me',
    });

    // 8. 403 Access Denied (Guru tries to access /accounts)
    await navigateSPA(page, '/accounts');
    await recordScreenshot(page, {
      category: '11_ERROR_AND_EMPTY_STATES',
      role: 'Guru',
      module: 'RBAC',
      pageName: 'Akses Ditolak (403)',
      route: '/accounts',
      routeComponent: 'ProtectedRoute',
      state: 'access-denied-403',
      captionText: 'Penolakan Akses RBAC (HTTP 403) Saat Guru Mengakses Manajemen Akun',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 7 — WALI KELAS SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 7: Wali Kelas Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.wali_kelas);

    // 1. Wali Kelas Dashboard
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Dashboard',
      pageName: 'Dashboard Wali Kelas',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Wali Kelas dengan Pantauan Khusus Rombel Binaan',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Students List
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Data Master',
      pageName: 'Data Siswa Kelas Binaan',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'default',
      captionText: 'Daftar Siswa Kelas Binaan Wali Kelas',
      apiDependency: 'GET /api/master/students',
    });

    // 3. Attendance Record
    await navigateSPA(page, '/attendance/record');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Presensi',
      pageName: 'Pencatatan Presensi Kelas Binaan',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'default',
      captionText: 'Formulir Pencatatan Kehadiran Siswa Kelas Binaan',
      apiDependency: 'GET /api/attendance/classes',
    });

    // 4. Attendance Recap
    await navigateSPA(page, '/attendance/recap');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Presensi',
      pageName: 'Rekap Presensi Kelas Binaan',
      route: '/attendance/recap',
      routeComponent: 'AttendanceRecapPage',
      state: 'default',
      captionText: 'Rekapitulasi Tingkat Kehadiran Siswa Kelas Binaan',
      apiDependency: 'GET /api/attendance/recap',
    });

    // 5. Case List & Case Detail
    await navigateSPA(page, '/cases');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Kesiswaan',
      pageName: 'Daftar Kasus Siswa Binaan',
      route: '/cases',
      routeComponent: 'CaseListPage',
      state: 'default',
      captionText: 'Pemantauan Kasus Kesiswaan Siswa dalam Kelas Binaan',
      apiDependency: 'GET /api/student-affairs/cases',
    });

    // Case detail for a safe case
    await navigateSPA(page, '/cases/3');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Kesiswaan',
      pageName: 'Detail Kasus Kesiswaan',
      route: '/cases/3',
      routeComponent: 'CaseDetailPage',
      state: 'default',
      captionText: 'Detail Perkembangan Penanganan Kasus dan Catatan Pembinaan',
      apiDependency: 'GET /api/student-affairs/cases/3',
    });

    // 6. Profile
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '04_WALI_KELAS',
      role: 'Wali Kelas',
      module: 'Profil',
      pageName: 'Profil Wali Kelas',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Informasi Penugasan Wali Kelas dan Konteks Sesi',
      apiDependency: 'GET /api/auth/me',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 8 — KESISWAAN SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 8: Kesiswaan Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.kesiswaan);

    // 1. Kesiswaan Dashboard
    await recordScreenshot(page, {
      category: '05_KESISWAAN',
      role: 'Kesiswaan',
      module: 'Dashboard',
      pageName: 'Dashboard Kesiswaan & BK',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Kesiswaan dengan Rekapitulasi Kasus dan Pembinaan',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Students List
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: '05_KESISWAAN',
      role: 'Kesiswaan',
      module: 'Data Master',
      pageName: 'Data Siswa Terpadu',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'default',
      captionText: 'Pencarian Profil dan Catatan Induk Siswa',
      apiDependency: 'GET /api/master/students',
    });

    // 3. Case List
    await navigateSPA(page, '/cases');
    await recordScreenshot(page, {
      category: '05_KESISWAAN',
      role: 'Kesiswaan',
      module: 'Kesiswaan',
      pageName: 'Manajemen Kasus Kesiswaan',
      route: '/cases',
      routeComponent: 'CaseListPage',
      state: 'default',
      captionText: 'Daftar Kasus Kesiswaan dan Bimbingan Konseling Sekolah',
      apiDependency: 'GET /api/student-affairs/cases',
    });

    // 4. Add Case Modal
    const tambahKasusBtn = page.getByRole('button', { name: /Tambah Kasus|Catat Kasus/i }).first();
    if (await tambahKasusBtn.count() > 0) {
      await tambahKasusBtn.click();
      await page.waitForTimeout(500);
      await recordScreenshot(page, {
        category: '05_KESISWAAN',
        role: 'Kesiswaan',
        module: 'Kesiswaan',
        pageName: 'Form Pencatatan Kasus Baru',
        route: '/cases',
        routeComponent: 'CaseListPage',
        state: 'modal',
        captionText: 'Dialog Formulir Pencatatan Kasus dan Bimbingan Siswa Baru',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(400);
    }

    // 5. Case Detail
    await navigateSPA(page, '/cases/1');
    await recordScreenshot(page, {
      category: '05_KESISWAAN',
      role: 'Kesiswaan',
      module: 'Kesiswaan',
      pageName: 'Detail Kasus & Timeline Pembinaan',
      route: '/cases/1',
      routeComponent: 'CaseDetailPage',
      state: 'default',
      captionText: 'Detail Kasus Kesiswaan Menampilkan Riwayat Tindakan dan Timeline',
      apiDependency: 'GET /api/student-affairs/cases/1',
    });

    // 6. Case Status Transition Modal
    const ubahStatusBtn = page.getByRole('button', { name: /Ubah Status|Perbarui Status|Tindak Lanjut/i }).first();
    if (await ubahStatusBtn.count() > 0) {
      await ubahStatusBtn.click();
      await page.waitForTimeout(500);
      await recordScreenshot(page, {
        category: '05_KESISWAAN',
        role: 'Kesiswaan',
        module: 'Kesiswaan',
        pageName: 'Form Transisi Status Kasus',
        route: '/cases/1',
        routeComponent: 'CaseDetailPage',
        state: 'transition-modal',
        captionText: 'Dialog Perubahan Status Penanganan Kasus dan Catatan Tindakan',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(400);
    }

    // 7. Profile
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '05_KESISWAAN',
      role: 'Kesiswaan',
      module: 'Profil',
      pageName: 'Profil Kesiswaan',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Profil Staf Kesiswaan dan Otoritas Penanganan Masalah Siswa',
      apiDependency: 'GET /api/auth/me',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 9 — TATA USAHA SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 9: Tata Usaha Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.tata_usaha);

    // 1. Tata Usaha Dashboard
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Dashboard',
      pageName: 'Dashboard Tata Usaha',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Tata Usaha Menampilkan Volume Layanan dan Permohonan',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Requests List
    await navigateSPA(page, '/requests');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Administrasi Persuratan',
      pageName: 'Daftar Permohonan Surat',
      route: '/requests',
      routeComponent: 'RequestListPage',
      state: 'default',
      captionText: 'Tabel Pengelolaan Layanan Permohonan Surat Administrasi Sekolah',
      apiDependency: 'GET /api/administration/requests',
    });

    // 3. New Request Form (/requests/new)
    await navigateSPA(page, '/requests/new');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Administrasi Persuratan',
      pageName: 'Formulir Permohonan Surat Baru',
      route: '/requests/new',
      routeComponent: 'NewRequestPage',
      state: 'form',
      captionText: 'Formulir Entri Pengajuan Surat Baru dan Unggah Berkas Persyaratan',
      apiDependency: 'GET /api/administration/services',
    });

    // 4. Request Detail (/requests/13)
    await navigateSPA(page, '/requests/13');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Administrasi Persuratan',
      pageName: 'Detail Permohonan Surat',
      route: '/requests/13',
      routeComponent: 'RequestDetailPage',
      state: 'default',
      captionText: 'Detail Riwayat Status Permohonan Surat dan Validasi Dokumen',
      apiDependency: 'GET /api/administration/requests/13',
    });

    // 5. Document Archive
    await navigateSPA(page, '/documents');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Arsip Dokumen',
      pageName: 'Arsip Dokumen Digital Terbit',
      route: '/documents',
      routeComponent: 'DocumentArchivePage',
      state: 'default',
      captionText: 'Penyimpanan dan Repositori Surat Resmi Terbit Sekolah',
      apiDependency: 'GET /api/administration/documents',
    });

    // 6. Reports (TU View)
    await navigateSPA(page, '/reports');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Pelaporan',
      pageName: 'Laporan Administrasi Sekolah',
      route: '/reports',
      routeComponent: 'ReportsPage',
      state: 'default',
      captionText: 'Laporan Layanan Administrasi dan Statistik Pelayanan Surat',
      apiDependency: 'GET /api/reports/services',
    });

    // 7. Profile
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '06_TATA_USAHA',
      role: 'Tata Usaha',
      module: 'Profil',
      pageName: 'Profil Staf Tata Usaha',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Profil Staf Pengelola Layanan Persuratan Sekolah',
      apiDependency: 'GET /api/auth/me',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 10 — PIMPINAN SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 10: Pimpinan Pages ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.pimpinan);

    // 1. Pimpinan Executive Dashboard
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Dashboard',
      pageName: 'Dashboard Eksekutif Kepala Sekolah',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      captionText: 'Dashboard Eksekutif Pimpinan Menyajikan KPI Sekolah Terpadu',
      apiDependency: 'GET /api/reports/dashboard/stats',
    });

    // 2. Approvals Queue
    await navigateSPA(page, '/approvals');
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Disposisi & Persetujuan',
      pageName: 'Antrean Persetujuan Surat',
      route: '/approvals',
      routeComponent: 'ApprovalsQueuePage',
      state: 'default',
      captionText: 'Antrean Dokumen Menunggu Tanda Tangan dan Persetujuan Kepala Sekolah',
      apiDependency: 'GET /api/administration/requests?status=MENUNGGU_PERSETUJUAN',
    });

    // 3. Approval Detail (/requests/20)
    await navigateSPA(page, '/requests/20');
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Disposisi & Persetujuan',
      pageName: 'Pemeriksaan Berkas Disposisi',
      route: '/requests/20',
      routeComponent: 'RequestDetailPage',
      state: 'default',
      captionText: 'Detail Permohonan dengan Tombol Aksi Persetujuan / Penolakan Disposisi',
      apiDependency: 'GET /api/administration/requests/20',
    });

    // 4. Approval Action Confirmation Dialog
    const setujuiBtn = page.getByRole('button', { name: /Setujui|Disposisi/i }).first();
    if (await setujuiBtn.count() > 0) {
      await setujuiBtn.click();
      await page.waitForTimeout(500);
      await recordScreenshot(page, {
        category: '07_PIMPINAN',
        role: 'Pimpinan',
        module: 'Disposisi & Persetujuan',
        pageName: 'Dialog Konfirmasi Persetujuan',
        route: '/requests/20',
        routeComponent: 'RequestDetailPage',
        state: 'approval-modal',
        captionText: 'Dialog Konfirmasi Persetujuan Layanan Surat oleh Pimpinan',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(400);
    }

    // 5. Document Archive (Pimpinan View)
    await navigateSPA(page, '/documents');
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Arsip Dokumen',
      pageName: 'Arsip Surat Digital Sekolah',
      route: '/documents',
      routeComponent: 'DocumentArchivePage',
      state: 'default',
      captionText: 'Arsip Seluruh Dokumen Digital Terbit SMA Negeri 1 Bunut',
      apiDependency: 'GET /api/administration/documents',
    });

    // 6. Reports (Pimpinan Executive View)
    await navigateSPA(page, '/reports');
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Pelaporan',
      pageName: 'Laporan Eksekutif Terpadu',
      route: '/reports',
      routeComponent: 'ReportsPage',
      state: 'default',
      captionText: 'Laporan Terpadu Tingkat Sekolah dan Kontrol Ekspor Data Excel/PDF',
      apiDependency: 'GET /api/reports/summary',
    });

    // 7. Profile
    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '07_PIMPINAN',
      role: 'Pimpinan',
      module: 'Profil',
      pageName: 'Profil Kepala Sekolah',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'default',
      captionText: 'Profil Kepala Sekolah dan Otoritas Kebijakan Institusional',
      apiDependency: 'GET /api/auth/me',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 11 — SHARED COMPONENT SCREENSHOT CAPTURE
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 11: Shared Components ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.admin);

    // AppHeader
    const headerLoc = page.locator('header').first();
    if (await headerLoc.count() > 0) {
      await recordScreenshot(page, {
        category: '08_SHARED_COMPONENTS',
        role: 'Shared',
        module: 'Komponen Tata Letak',
        pageName: 'Komponen AppHeader',
        route: '/dashboard',
        routeComponent: 'AppHeader',
        state: 'default',
        locator: headerLoc,
        captionText: 'Komponen Header Navigasi dengan Judul Halaman dan Profil',
      });
    }

    // AppSidebar Expanded
    const sidebarLoc = page.locator('aside').first();
    if (await sidebarLoc.count() > 0) {
      await recordScreenshot(page, {
        category: '08_SHARED_COMPONENTS',
        role: 'Shared',
        module: 'Komponen Tata Letak',
        pageName: 'Komponen AppSidebar Terbuka',
        route: '/dashboard',
        routeComponent: 'AppSidebar',
        state: 'expanded',
        locator: sidebarLoc,
        captionText: 'Komponen Sidebar Navigasi Menu Peran Terbuka Penuh',
      });
    }

    // Profile Dropdown Menu open
    const profileBtn = page.locator('header button[aria-expanded]').first();
    if (await profileBtn.count() > 0) {
      await profileBtn.click();
      await page.waitForTimeout(400);
      await recordScreenshot(page, {
        category: '08_SHARED_COMPONENTS',
        role: 'Shared',
        module: 'Komponen Navigasi',
        pageName: 'Menu Dropdown Profil Sesi',
        route: '/dashboard',
        routeComponent: 'AppHeader',
        state: 'dropdown-open',
        captionText: 'Menu Dropdown Profil Pengguna dan Penggantian Peran Sesi',
      });
      await page.keyboard.press('Escape');
    }

    // DataTable & Pagination (from /students)
    await navigateSPA(page, '/students');
    const tableLoc = page.locator('table').first();
    if (await tableLoc.count() > 0) {
      await recordScreenshot(page, {
        category: '08_SHARED_COMPONENTS',
        role: 'Shared',
        module: 'Komponen Data',
        pageName: 'Komponen DataTable',
        route: '/students',
        routeComponent: 'DataTable',
        state: 'table-view',
        locator: tableLoc,
        captionText: 'Komponen Tabel Data Enterprise Responsif dengan Sorting dan Aksi',
      });
    }

    // MetricCard (from dashboard)
    await navigateSPA(page, '/dashboard');
    const metricCardLoc = page.locator('div[class*="rounded-card"]').first();
    if (await metricCardLoc.count() > 0) {
      await recordScreenshot(page, {
        category: '08_SHARED_COMPONENTS',
        role: 'Shared',
        module: 'Komponen Data',
        pageName: 'Komponen MetricCard',
        route: '/dashboard',
        routeComponent: 'MetricCard',
        state: 'card-view',
        locator: metricCardLoc,
        captionText: 'Komponen Kartu Metrik Statistik Ringkasan Data',
      });
    }

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 12 — END-TO-END WORKFLOW SCREENSHOTS
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 12: End-to-End Workflows ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();

    // WORKFLOW A: Autentikasi dan Navigasi
    await page.goto(`${BASE_URL}/login`);
    await waitForAppReady(page);
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Shared',
      module: 'Workflow A',
      pageName: 'Formulir Masuk Sistem',
      route: '/login',
      routeComponent: 'LoginPage',
      state: 'workflow-a-step-01',
      customFilename: 'workflow-a__step-01__login-form.png',
      captionText: 'Alur A — Langkah 1: Pengguna Mengakses Halaman Masuk',
    });

    await page.fill('#username', 'admin');
    await page.fill('#password', 'Password123!');
    await page.click('button[type="submit"]');
    await page.waitForURL('**/dashboard');
    await waitForAppReady(page);

    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow A',
      pageName: 'Dashboard Pasca Masuk',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'workflow-a-step-02',
      customFilename: 'workflow-a__step-02__admin-dashboard.png',
      captionText: 'Alur A — Langkah 2: Berhasil Masuk ke Dashboard Sesuai Peran',
    });

    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow A',
      pageName: 'Navigasi Menu Sidebar',
      route: '/dashboard',
      routeComponent: 'AppSidebar',
      state: 'workflow-a-step-03',
      locator: page.locator('aside').first(),
      customFilename: 'workflow-a__step-03__sidebar-navigation.png',
      captionText: 'Alur A — Langkah 3: Navigasi Sidebar Berbasis Hak Akses RBAC',
    });

    await navigateSPA(page, '/profile');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow A',
      pageName: 'Pemeriksaan Profil Sesi',
      route: '/profile',
      routeComponent: 'ProfilePage',
      state: 'workflow-a-step-04',
      customFilename: 'workflow-a__step-04__profile-view.png',
      captionText: 'Alur A — Langkah 4: Verifikasi Profil dan Konteks Sesi Pengguna',
    });

    // WORKFLOW B: Integrasi Master Data
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow B',
      pageName: 'Daftar Siswa Master',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'workflow-b-step-01',
      customFilename: 'workflow-b__step-01__student-list.png',
      captionText: 'Alur B — Langkah 1: Membuka Daftar Induk Siswa',
    });

    const addStudent = page.getByRole('button', { name: /Tambah Siswa/i }).first();
    if (await addStudent.count() > 0) {
      await addStudent.click();
      await page.waitForTimeout(400);
      await recordScreenshot(page, {
        category: '09_END_TO_END_WORKFLOWS',
        role: 'Administrator',
        module: 'Workflow B',
        pageName: 'Dialog Registrasi Siswa',
        route: '/students',
        routeComponent: 'StudentListPage',
        state: 'workflow-b-step-02',
        customFilename: 'workflow-b__step-02__student-create-modal.png',
        captionText: 'Alur B — Langkah 2: Dialog Penambahan Data Siswa Baru',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(300);
    }

    await navigateSPA(page, '/academic');
    const tabClassesB = page.getByRole('button', { name: /Rombongan Belajar/i }).first();
    if (await tabClassesB.count() > 0) {
      await tabClassesB.click();
      await waitForAppReady(page);
    }
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow B',
      pageName: 'Master Rombongan Belajar',
      route: '/academic',
      routeComponent: 'AcademicMasterPage',
      state: 'workflow-b-step-03',
      customFilename: 'workflow-b__step-03__academic-master-classes.png',
      captionText: 'Alur B — Langkah 3: Pengaturan Rombongan Belajar (Kelas)',
    });

    await navigateSPA(page, '/assignments');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Administrator',
      module: 'Workflow B',
      pageName: 'Penempatan Rombel dan Guru',
      route: '/assignments',
      routeComponent: 'AssignmentsPage',
      state: 'workflow-b-step-04',
      customFilename: 'workflow-b__step-04__assignments-page.png',
      captionText: 'Alur B — Langkah 4: Penempatan Siswa dan Penugasan Mengajar Guru',
    });

    await context.close();
  }

  // WORKFLOW C: Presensi Siswa (as Guru)
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.guru);

    await navigateSPA(page, '/attendance/record');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Guru',
      module: 'Workflow C',
      pageName: 'Pemilihan Kelas Presensi',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'workflow-c-step-01',
      customFilename: 'workflow-c__step-01__class-selection.png',
      captionText: 'Alur C — Langkah 1: Memilih Kelas dan Tanggal Pencatatan Presensi',
    });

    const sel = page.locator('select').first();
    if (await sel.count() > 0) {
      const opts = await sel.locator('option').all();
      if (opts.length > 1) {
        await sel.selectOption(await opts[1].getAttribute('value'));
        await waitForAppReady(page);
      }
    }
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Guru',
      module: 'Workflow C',
      pageName: 'Roster Siswa Kelas',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'workflow-c-step-02',
      customFilename: 'workflow-c__step-02__student-roster.png',
      captionText: 'Alur C — Langkah 2: Roster Siswa Ditampilkan untuk Dicatat Kehadirannya',
    });

    const markBtn = page.getByRole('button', { name: /Tandai Semua Hadir/i }).first();
    if (await markBtn.count() > 0) {
      await markBtn.click();
      await page.waitForTimeout(300);
    }
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Guru',
      module: 'Workflow C',
      pageName: 'Pengisian Presensi Kelas',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'workflow-c-step-03',
      customFilename: 'workflow-c__step-03__attendance-marking.png',
      captionText: 'Alur C — Langkah 3: Pengisian Status Kehadiran (Hadir/Sakit/Izin/Alpa)',
    });

    await navigateSPA(page, '/attendance/recap');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Guru',
      module: 'Workflow C',
      pageName: 'Rekapitulasi Kehadiran',
      route: '/attendance/recap',
      routeComponent: 'AttendanceRecapPage',
      state: 'workflow-c-step-04',
      customFilename: 'workflow-c__step-04__attendance-recap.png',
      captionText: 'Alur C — Langkah 4: Tampilan Rekapitulasi Presensi Kumulatif',
    });

    await context.close();
  }

  // WORKFLOW D: Administrasi Kesiswaan (as Kesiswaan)
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.kesiswaan);

    await navigateSPA(page, '/cases');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Kesiswaan',
      module: 'Workflow D',
      pageName: 'Daftar Kasus Kesiswaan',
      route: '/cases',
      routeComponent: 'CaseListPage',
      state: 'workflow-d-step-01',
      customFilename: 'workflow-d__step-01__case-list.png',
      captionText: 'Alur D — Langkah 1: Monitoring Kasus Kesiswaan & Bimbingan Konseling',
    });

    const addCase = page.getByRole('button', { name: /Tambah Kasus|Catat Kasus/i }).first();
    if (await addCase.count() > 0) {
      await addCase.click();
      await page.waitForTimeout(400);
      await recordScreenshot(page, {
        category: '09_END_TO_END_WORKFLOWS',
        role: 'Kesiswaan',
        module: 'Workflow D',
        pageName: 'Pencatatan Masalah Siswa',
        route: '/cases',
        routeComponent: 'CaseListPage',
        state: 'workflow-d-step-02',
        customFilename: 'workflow-d__step-02__case-create-modal.png',
        captionText: 'Alur D — Langkah 2: Formulir Registrasi Kasus Baru Siswa',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(300);
    }

    await navigateSPA(page, '/cases/1');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Kesiswaan',
      module: 'Workflow D',
      pageName: 'Timeline Kasus dan Tindakan',
      route: '/cases/1',
      routeComponent: 'CaseDetailPage',
      state: 'workflow-d-step-03',
      customFilename: 'workflow-d__step-03__case-detail-timeline.png',
      captionText: 'Alur D — Langkah 3: Riwayat Tindak Lanjut dan Konseling Terpadu',
    });

    const transitionBtn = page.getByRole('button', { name: /Ubah Status|Perbarui Status|Tindak Lanjut/i }).first();
    if (await transitionBtn.count() > 0) {
      await transitionBtn.click();
      await page.waitForTimeout(400);
      await recordScreenshot(page, {
        category: '09_END_TO_END_WORKFLOWS',
        role: 'Kesiswaan',
        module: 'Workflow D',
        pageName: 'Transisi Status Kasus',
        route: '/cases/1',
        routeComponent: 'CaseDetailPage',
        state: 'workflow-d-step-04',
        customFilename: 'workflow-d__step-04__case-transition-modal.png',
        captionText: 'Alur D — Langkah 4: Pembaruan Status Penanganan dan Penyelesaian Masalah',
      });
      await page.keyboard.press('Escape');
      await page.waitForTimeout(300);
    }

    await context.close();
  }

  // WORKFLOW E: Persuratan dan Disposisi
  {
    // Part 1: as Tata Usaha
    const contextTU = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const pageTU = await contextTU.newPage();
    await loginUser(pageTU, ACCOUNTS.tata_usaha);

    await navigateSPA(pageTU, '/requests');
    await recordScreenshot(pageTU, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Tata Usaha',
      module: 'Workflow E',
      pageName: 'Daftar Layanan Persuratan',
      route: '/requests',
      routeComponent: 'RequestListPage',
      state: 'workflow-e-step-01',
      customFilename: 'workflow-e__step-01__tu-request-list.png',
      captionText: 'Alur E — Langkah 1: Pengelolaan Permohonan Surat Masuk TU',
    });

    await navigateSPA(pageTU, '/requests/new');
    await recordScreenshot(pageTU, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Tata Usaha',
      module: 'Workflow E',
      pageName: 'Entri Permohonan Baru',
      route: '/requests/new',
      routeComponent: 'NewRequestPage',
      state: 'workflow-e-step-02',
      customFilename: 'workflow-e__step-02__tu-request-create-form.png',
      captionText: 'Alur E — Langkah 2: Formulir Pengajuan Surat dan Upload Berkas Persyaratan',
    });

    await navigateSPA(pageTU, '/requests/13');
    await recordScreenshot(pageTU, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Tata Usaha',
      module: 'Workflow E',
      pageName: 'Validasi Berkas Persuratan',
      route: '/requests/13',
      routeComponent: 'RequestDetailPage',
      state: 'workflow-e-step-03',
      customFilename: 'workflow-e__step-03__tu-request-detail.png',
      captionText: 'Alur E — Langkah 3: Verifikasi Berkas dan Pengajuan ke Kepala Sekolah',
    });
    await contextTU.close();

    // Part 2: as Pimpinan
    const contextPimpinan = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const pagePimpinan = await contextPimpinan.newPage();
    await loginUser(pagePimpinan, ACCOUNTS.pimpinan);

    await navigateSPA(pagePimpinan, '/approvals');
    await recordScreenshot(pagePimpinan, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow E',
      pageName: 'Antrean Persetujuan Pimpinan',
      route: '/approvals',
      routeComponent: 'ApprovalsQueuePage',
      state: 'workflow-e-step-04',
      customFilename: 'workflow-e__step-04__pimpinan-approvals-queue.png',
      captionText: 'Alur E — Langkah 4: Antrean Disposisi Masuk pada Kepala Sekolah',
    });

    await navigateSPA(pagePimpinan, '/requests/20');
    await recordScreenshot(pagePimpinan, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow E',
      pageName: 'Persetujuan Disposisi',
      route: '/requests/20',
      routeComponent: 'RequestDetailPage',
      state: 'workflow-e-step-05',
      customFilename: 'workflow-e__step-05__pimpinan-approval-detail.png',
      captionText: 'Alur E — Langkah 5: Peninjauan Berkas dan Pemberian Persetujuan Disposisi',
    });

    await navigateSPA(pagePimpinan, '/documents');
    await recordScreenshot(pagePimpinan, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow E',
      pageName: 'Penerbitan Arsip Digital',
      route: '/documents',
      routeComponent: 'DocumentArchivePage',
      state: 'workflow-e-step-06',
      customFilename: 'workflow-e__step-06__document-archive.png',
      captionText: 'Alur E — Langkah 6: Surat Resmi Diterbitkan dan Tersimpan di Arsip Digital',
    });
    await contextPimpinan.close();
  }

  // WORKFLOW F: Dashboard dan Pelaporan
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.pimpinan);

    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow F',
      pageName: 'Executive KPI Dashboard',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'workflow-f-step-01',
      customFilename: 'workflow-f__step-01__pimpinan-executive-dashboard.png',
      captionText: 'Alur F — Langkah 1: Monitoring Ringkasan Kinerja Institusi Sekolah',
    });

    await navigateSPA(page, '/reports');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow F',
      pageName: 'Pusat Laporan Terpadu',
      route: '/reports',
      routeComponent: 'ReportsPage',
      state: 'workflow-f-step-02',
      customFilename: 'workflow-f__step-02__reports-overview.png',
      captionText: 'Alur F — Langkah 2: Pusat Laporan Administrasi, Akademik, dan Presensi',
    });

    // Attendance Recap export view
    await navigateSPA(page, '/attendance/recap');
    await recordScreenshot(page, {
      category: '09_END_TO_END_WORKFLOWS',
      role: 'Pimpinan',
      module: 'Workflow F',
      pageName: 'Rekapitulasi Kehadiran & Ekspor',
      route: '/attendance/recap',
      routeComponent: 'AttendanceRecapPage',
      state: 'workflow-f-step-03',
      customFilename: 'workflow-f__step-03__attendance-recap-export-view.png',
      captionText: 'Alur F — Langkah 3: Evaluasi Data Presensi dan Ekspor Dokumen',
    });

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 13 — RESPONSIVE SCREENSHOT CAPTURE (Laptop, Tablet, Mobile)
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 13: Responsive Views ---');
  for (const vpKey of ['desktop', 'laptop', 'tablet', 'mobile']) {
    const vp = VIEWPORTS[vpKey];
    console.log(`Capturing responsive layout for: ${vpKey} (${vp.width}x${vp.height})`);

    const context = await browser.newContext({
      viewport: { width: vp.width, height: vp.height },
      deviceScaleFactor: vp.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.admin);

    // 1. Dashboard
    await recordScreenshot(page, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Administrator',
      module: 'Responsif',
      pageName: 'Dashboard',
      route: '/dashboard',
      routeComponent: 'DashboardPage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `administrator__dashboard__overview__default__${vpKey}.png`,
      captionText: `Tampilan Dashboard Administrator pada Resolusi ${vpKey.toUpperCase()}`,
    });

    // 2. Students List
    await navigateSPA(page, '/students');
    await recordScreenshot(page, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Administrator',
      module: 'Responsif',
      pageName: 'Data Siswa',
      route: '/students',
      routeComponent: 'StudentListPage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `administrator__students__list__default__${vpKey}.png`,
      captionText: `Tampilan Tabel Data Siswa pada Resolusi ${vpKey.toUpperCase()}`,
    });

    // 3. Accounts
    await navigateSPA(page, '/accounts');
    await recordScreenshot(page, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Administrator',
      module: 'Responsif',
      pageName: 'Manajemen Akun',
      route: '/accounts',
      routeComponent: 'AccountManagementPage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `administrator__accounts__list__default__${vpKey}.png`,
      captionText: `Tampilan Manajemen Akun pada Resolusi ${vpKey.toUpperCase()}`,
    });

    // 4. Academic Master
    await navigateSPA(page, '/academic');
    await recordScreenshot(page, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Administrator',
      module: 'Responsif',
      pageName: 'Data Akademik',
      route: '/academic',
      routeComponent: 'AcademicMasterPage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `administrator__academic__master__default__${vpKey}.png`,
      captionText: `Tampilan Data Akademik pada Resolusi ${vpKey.toUpperCase()}`,
    });

    await context.close();
  }

  // Additional responsive views for Guru & Pimpinan
  for (const vpKey of ['tablet', 'mobile']) {
    const vp = VIEWPORTS[vpKey];
    // Guru attendance record
    const ctxG = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: vp.deviceScaleFactor });
    const pageG = await ctxG.newPage();
    await loginUser(pageG, ACCOUNTS.guru);
    await navigateSPA(pageG, '/attendance/record');
    await recordScreenshot(pageG, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Guru',
      module: 'Responsif',
      pageName: 'Presensi Harian',
      route: '/attendance/record',
      routeComponent: 'RecordAttendancePage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `guru__attendance__record__default__${vpKey}.png`,
      captionText: `Tampilan Formulir Presensi Guru pada Resolusi ${vpKey.toUpperCase()}`,
    });
    await ctxG.close();

    // Pimpinan dashboard & approvals
    const ctxP = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: vp.deviceScaleFactor });
    const pageP = await ctxP.newPage();
    await loginUser(pageP, ACCOUNTS.pimpinan);
    await navigateSPA(pageP, '/approvals');
    await recordScreenshot(pageP, {
      category: `10_RESPONSIVE/${vpKey}`,
      role: 'Pimpinan',
      module: 'Responsif',
      pageName: 'Antrean Persetujuan',
      route: '/approvals',
      routeComponent: 'ApprovalsQueuePage',
      state: 'default',
      viewportName: vpKey,
      customFilename: `pimpinan__approvals__queue__default__${vpKey}.png`,
      captionText: `Tampilan Antrean Persetujuan Kepala Sekolah pada Resolusi ${vpKey.toUpperCase()}`,
    });
    await ctxP.close();
  }

  // -------------------------------------------------------------
  // PHASE 14 — ERROR AND EMPTY STATES
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 14: Error and Empty States ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.admin);

    // Empty search results on students list
    await navigateSPA(page, '/students');
    const searchInput = page.locator('input[placeholder*="Cari"], input[type="search"], input[type="text"]').first();
    if (await searchInput.count() > 0) {
      await searchInput.fill('xyz999tidakditemukan');
      await page.waitForTimeout(600);
      await recordScreenshot(page, {
        category: '11_ERROR_AND_EMPTY_STATES',
        role: 'Administrator',
        module: 'Empty State',
        pageName: 'Pencarian Tanpa Hasil',
        route: '/students',
        routeComponent: 'StudentListPage',
        state: 'empty-search-results',
        captionText: 'State Antarmuka Saat Pencarian Tidak Menghasilkan Data',
      });
      await searchInput.fill('');
      await page.waitForTimeout(400);
    }

    await context.close();
  }

  // -------------------------------------------------------------
  // PHASE 15 — REPORTS AND EXPORTS
  // -------------------------------------------------------------
  console.log('\n--- Capturing Phase 15: Reports and Exports ---');
  {
    const context = await browser.newContext({
      viewport: { width: VIEWPORTS.desktop.width, height: VIEWPORTS.desktop.height },
      deviceScaleFactor: VIEWPORTS.desktop.deviceScaleFactor,
    });
    const page = await context.newPage();
    await loginUser(page, ACCOUNTS.pimpinan);

    await navigateSPA(page, '/reports');
    await recordScreenshot(page, {
      category: '12_REPORTS_AND_EXPORTS',
      role: 'Pimpinan',
      module: 'Pelaporan',
      pageName: 'Tampilan Pusat Pelaporan',
      route: '/reports',
      routeComponent: 'ReportsPage',
      state: 'default',
      captionText: 'Pusat Pelaporan Terpadu Eksekutif Sekolah',
    });

    await navigateSPA(page, '/attendance/recap');
    await recordScreenshot(page, {
      category: '12_REPORTS_AND_EXPORTS',
      role: 'Pimpinan',
      module: 'Pelaporan',
      pageName: 'Rekapitulasi Kehadiran Tingkat Sekolah',
      route: '/attendance/recap',
      routeComponent: 'AttendanceRecapPage',
      state: 'default',
      captionText: 'Rekapitulasi Kehadiran Siswa Siap Ekspor Format XLS/PDF',
    });

    await context.close();
  }

  await browser.close();
  console.log(`\n=== CAPTURE COMPLETE! TOTAL CAPTURED: ${manifest.length} SCREENSHOTS ===`);

  // Write manifests
  writeManifests();
}

function writeManifests() {
  const indexDir = path.join(OUTPUT_ROOT, '00_INDEX');
  fs.mkdirSync(indexDir, { recursive: true });

  // 1. JSON Manifest
  const jsonPath = path.join(indexDir, 'SCREENSHOT_MANIFEST.json');
  fs.writeFileSync(jsonPath, JSON.stringify(manifest, null, 2), 'utf-8');
  console.log(`Wrote JSON manifest: ${jsonPath}`);

  // 2. CSV Manifest
  const csvHeaders = [
    'screenshot_id',
    'filename',
    'relative_path',
    'role',
    'module',
    'page',
    'route',
    'route_component',
    'state',
    'viewport',
    'viewport_width',
    'viewport_height',
    'capture_type',
    'data_classification',
    'capture_status',
    'captured_at',
    'caption_id',
    'caption_id_text',
    'api_dependency',
    'file_size_bytes',
    'sha256'
  ];
  const csvRows = [csvHeaders.join(',')];
  for (const item of manifest) {
    const row = csvHeaders.map(h => {
      const val = String(item[h] ?? '').replace(/"/g, '""');
      return `"${val}"`;
    });
    csvRows.push(row.join(','));
  }
  const csvPath = path.join(indexDir, 'SCREENSHOT_MANIFEST.csv');
  fs.writeFileSync(csvPath, csvRows.join('\n'), 'utf-8');
  console.log(`Wrote CSV manifest: ${csvPath}`);
}

run().catch((err) => {
  console.error('Fatal error during screenshot automation:', err);
  process.exit(1);
});
