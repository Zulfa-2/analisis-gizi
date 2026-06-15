// Gender card selection visual feedback
document.querySelectorAll('.gender-card').forEach(function(card) {
    card.addEventListener('click', function() {
        document.querySelectorAll('.gender-inner').forEach(function(inner) {
            inner.style.transform = '';
        });
    });
});

// Button & form elements
const form = document.querySelector('.form');
const btn = document.querySelector('.btn-cek');
const btnText = document.querySelector('.btn-text');
const btnIcon = document.querySelector('.btn-icon');

// Hapus pesan error
function clearError() {
    const old = document.getElementById('validasi-error');
    if (old) old.remove();
}

// Tampilkan pesan error
function showError(msg) {
    clearError();
    const div = document.createElement('div');
    div.id = 'validasi-error';
    div.style.cssText = [
        'background: linear-gradient(135deg, rgba(255,82,82,0.2), rgba(255,152,0,0.1))',
        'border: 1.5px solid rgba(255,82,82,0.5)',
        'border-radius: 14px',
        'padding: 14px 18px',
        'color: #ffab91',
        'font-size: 13px',
        'font-weight: 700',
        'margin-top: 12px'
    ].join(';');
    div.textContent = '⚠️ ' + msg;
    form.appendChild(div);
    div.scrollIntoView({ behavior: 'smooth', block: 'center' });
}

// Validasi & submit
if (form) {
    form.addEventListener('submit', function(e) {
        clearError();

        const umurVal = document.getElementById('umur').value;
        const tinggiVal = document.getElementById('tinggi').value;
        const umur = parseInt(umurVal);
        const tinggi = parseFloat(tinggiVal);

        // Validasi umur
        if (umurVal === '' || isNaN(umur)) {
            e.preventDefault();
            showError('Umur wajib diisi!');
            return;
        }
        if (umur < 0 || umur > 36) {
            e.preventDefault();
            showError('Umur harus antara 0 – 36 bulan!');
            return;
        }

        // Validasi tinggi
        if (tinggiVal === '' || isNaN(tinggi)) {
            e.preventDefault();
            showError('Tinggi badan wajib diisi!');
            return;
        }
        if (tinggi < 45) {
            e.preventDefault();
            showError('Tinggi badan minimal 45 cm!');
            return;
        }
        if (tinggi > 92) {
            e.preventDefault();
            showError('Tinggi badan maksimal 92 cm!');
            return;
        }

        // Lolos semua validasi — tampilkan loading
        btn.disabled = true;
        btnIcon.textContent = '⏳';
        btnText.textContent = 'Menganalisis...';
        btn.style.opacity = '0.8';
    });
}

// Input focus animation
document.querySelectorAll('.input-wrap input').forEach(function(input) {
    input.addEventListener('focus', function() {
        this.parentElement.style.transform = 'scale(1.01)';
    });
    input.addEventListener('blur', function() {
        this.parentElement.style.transform = '';
    });
});

// Auto scroll ke hasil kalau ada
const hasil = document.querySelector('.hasil-wrap');
if (hasil) {
    setTimeout(function() {
        hasil.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }, 300);
}