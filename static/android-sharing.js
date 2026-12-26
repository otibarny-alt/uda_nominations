(() => {
  const apk = document.getElementById('android-apk');
  const qr = document.getElementById('android-qr-file');
  const status = document.getElementById('android-share-status');
  const share = document.getElementById('share-android-qr');
  const copy = document.getElementById('copy-android-link');
  const scan = document.getElementById('scan-android-qr');
  const camera = document.getElementById('android-qr-camera');
  const video = document.getElementById('android-qr-video');
  const scanned = document.getElementById('scanned-android-link');
  let qrFile;
  let stream = null;
  let scanGeneration = 0;
  let scanTimer;

  if (typeof navigator.share === 'function' && typeof navigator.canShare === 'function') {
    fetch(qr.href).then(response => {
      if (!response.ok) throw new Error('QR image unavailable');
      return response.blob();
    }).then(blob => {
      qrFile = new File([blob], 'UDA_Android_Download_QR.png', {type: 'image/png'});
    }).catch(() => {});
  }

  share.addEventListener('click', async () => {
    if (!qrFile || !navigator.canShare?.({files: [qrFile]})) {
      status.textContent = 'Save the QR image, then share it from your device’s Downloads or Photos app.';
      return;
    }
    try {
      await navigator.share({title: 'UDA Android App QR code', files: [qrFile]});
      status.textContent = '';
    } catch (error) {
      if (error.name !== 'AbortError') status.textContent = 'Sharing couldn’t open. Save the QR image and share it from your device.';
    }
  });

  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(apk.href);
      status.textContent = 'APK link copied.';
    } catch {
      status.textContent = 'Touch and hold Download Android App, then choose Copy link.';
    }
  });

  function stopCamera() {
    scanGeneration += 1;
    clearTimeout(scanTimer);
    stream?.getTracks().forEach(track => track.stop());
    stream = null;
    video.srcObject = null;
    camera.hidden = true;
  }

  document.getElementById('stop-android-qr').addEventListener('click', stopCamera);
  document.getElementById('android-qr-options').addEventListener('toggle', event => {
    if (!event.currentTarget.open) stopCamera();
  });
  window.addEventListener('pagehide', stopCamera);

  scan.addEventListener('click', async () => {
    if (!('BarcodeDetector' in window) || !navigator.mediaDevices?.getUserMedia) {
      status.textContent = 'Use your phone’s Camera app to scan the QR code on another screen.';
      return;
    }

    stopCamera();
    const generation = scanGeneration;
    scanned.hidden = true;
    camera.hidden = false;
    try {
      const detector = new BarcodeDetector({formats: ['qr_code']});
      const acquired = await navigator.mediaDevices.getUserMedia({
        video: {facingMode: {ideal: 'environment'}}, audio: false
      });
      if (generation !== scanGeneration) {
        acquired.getTracks().forEach(track => track.stop());
        return;
      }
      stream = acquired;
      video.srcObject = stream;
      await video.play();
      status.textContent = 'Point the camera at the UDA APK QR code.';

      const detect = async () => {
        if (generation !== scanGeneration) return;
        try {
          const codes = await detector.detect(video);
          if (generation !== scanGeneration) return;
          if (codes.some(code => code.rawValue === apk.href)) {
            stopCamera();
            status.textContent = 'UDA APK QR code found.';
            scanned.href = apk.href;
            scanned.hidden = false;
            return;
          }
          if (codes.length) status.textContent = 'This code does not match the UDA APK download link.';
          scanTimer = setTimeout(detect, 250);
        } catch {
          if (generation === scanGeneration) {
            stopCamera();
            status.textContent = 'Scanning stopped. Try your phone’s Camera app.';
          }
        }
      };
      void detect();
    } catch {
      if (generation === scanGeneration) {
        stopCamera();
        status.textContent = 'The camera couldn’t start. Allow camera access or use your phone’s Camera app.';
      }
    }
  });
})();
