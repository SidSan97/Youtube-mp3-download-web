const form = document.getElementById('download-form');
const input = document.getElementById('video-url');
const btn = document.getElementById('submit-btn');
const statusEl = document.getElementById('status');
const downloadBtn = document.getElementById('download-btn');

const YOUTUBE_REGEX = /^(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:watch\?v=|embed\/|v\/)|youtu\.be\/)[\w-]+/;

function isValidYouTubeUrl(url) {
    return url && YOUTUBE_REGEX.test(url.trim());
}

function showStatus(message, type) {
    statusEl.textContent = message;
    statusEl.className = 'status' + (message ? ' show ' + (type || '') : '');
}

function showDownloadButton(downloadUrl) {
    downloadBtn.href = downloadUrl;
    downloadBtn.style.display = 'flex';
    downloadBtn.download = '';
}

function hideDownloadButton() {
    downloadBtn.style.display = 'none';
    downloadBtn.href = '#';
}

function setLoading(loading) {
    btn.disabled = loading;
    btn.classList.toggle('loading', loading);
}

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const url = input.value.trim();
    if (!url) return;

    if (!isValidYouTubeUrl(url)) {
        showStatus('URL inválida. Cole um link do YouTube (ex: youtube.com/watch?v=... ou youtu.be/...)', 'error');
        return;
    }

    setLoading(true);
    hideDownloadButton();
    showStatus('', '');

    try {
        const res = await fetch('/download', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url })
        });

        const data = await res.json().catch(() => ({}));

        if (res.ok && data.download_url) {
            showDownloadButton(data.download_url);
        } else {
            let msg = 'Erro ao processar. Verifique o link e tente novamente.';
            if (data.detail) {
                msg = Array.isArray(data.detail) ? data.detail[0]?.msg || msg : data.detail;
            } else if (data.message) {
                msg = data.message;
            }
            showStatus(msg, 'error');
        }
    } catch (err) {
        showStatus('Serviço temporariamente indisponível. Tente novamente.', 'error');
    } finally {
        setLoading(false);
    }
});