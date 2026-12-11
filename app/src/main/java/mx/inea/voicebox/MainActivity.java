package mx.inea.voicebox;

import android.Manifest;
import android.app.Activity;
import android.content.*;
import android.content.pm.PackageManager;
import android.media.MediaPlayer;
import android.media.MediaRecorder;
import android.net.Uri;
import android.os.*;
import android.provider.MediaStore;
import android.view.View;
import android.widget.*;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import androidx.core.content.FileProvider;
import org.json.*;
import java.io.*;
import java.net.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.*;

public class MainActivity extends AppCompatActivity {
    private static final String DEFAULT_URL = "https://voicebox.inea.mx";
    private static final String DEFAULT_REGISTRY = "https://voicebox.inea.mx/registro";
    private EditText etTexto, etNombreVoz, etUrl, etRegistro, etToken;
    private Spinner spVoces;
    private TextView tvEstado, tvMuestra;
    private ProgressBar progreso;
    private Button btnEscuchar, btnDescargar, btnCompartir, btnGrabar;
    private final List<String[]> voces = new ArrayList<>(); // {id, nombre}
    private File audioGenerado, muestraArchivo;
    private String muestraNombre = "muestra.m4a";
    private MediaPlayer player;
    private MediaRecorder recorder;
    private boolean grabando = false;
    private final ExecutorService io = Executors.newSingleThreadExecutor();
    private final Handler ui = new Handler(Looper.getMainLooper());

    private String base() {
        String u = getSharedPreferences("voicebox", MODE_PRIVATE).getString("base_url", DEFAULT_URL);
        return u == null ? DEFAULT_URL : u.replaceAll("/+$", "");
    }
    private void estado(String s) { ui.post(() -> tvEstado.setText(s)); }
    private void ocupado(boolean b) { ui.post(() -> progreso.setVisibility(b ? View.VISIBLE : View.GONE)); }

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        setContentView(R.layout.activity_main);
        etTexto = findViewById(R.id.etTexto); etNombreVoz = findViewById(R.id.etNombreVoz);
        etUrl = findViewById(R.id.etUrl); etRegistro = findViewById(R.id.etRegistro); etToken = findViewById(R.id.etToken); spVoces = findViewById(R.id.spVoces);
        tvEstado = findViewById(R.id.tvEstado); tvMuestra = findViewById(R.id.tvMuestra);
        progreso = findViewById(R.id.progreso);
        btnEscuchar = findViewById(R.id.btnEscuchar); btnDescargar = findViewById(R.id.btnDescargar);
        btnCompartir = findViewById(R.id.btnCompartir); btnGrabar = findViewById(R.id.btnGrabar);
        etUrl.setText(base());
        String regGuardado = getSharedPreferences("voicebox", MODE_PRIVATE)
            .getString("registry_url", DEFAULT_REGISTRY);
        // Migración 1.0.2: el Worker sirve /registro, no /registro.json
        if (regGuardado != null && regGuardado.endsWith("/registro.json"))
            regGuardado = regGuardado.substring(0, regGuardado.length() - ".json".length());
        etRegistro.setText(regGuardado);
        etToken.setText(getSharedPreferences("voicebox", MODE_PRIVATE).getString("bearer_token", ""));
        voces.add(new String[]{"default", "Voz por defecto"});
        pintarVoces();

        findViewById(R.id.btnRefrescar).setOnClickListener(v -> cargarVoces());
        findViewById(R.id.btnGenerar).setOnClickListener(v -> generar());
        findViewById(R.id.btnCrearVoz).setOnClickListener(v -> crearVoz());
        findViewById(R.id.btnGuardarUrl).setOnClickListener(v -> {
            String u = etUrl.getText().toString().trim().replaceAll("/+$", "");
            if (!u.startsWith("http")) { estado("⚠ La URL debe empezar con https://"); return; }
            getSharedPreferences("voicebox", MODE_PRIVATE).edit().putString("base_url", u)
                .putString("registry_url", etRegistro.getText().toString().trim())
                .putString("bearer_token", etToken.getText().toString().trim()).apply();
            estado("Ajustes guardados. Descubriendo servicio y probando conexión…"); descubrir();
        });
        findViewById(R.id.btnSubir).setOnClickListener(v -> {
            Intent i = new Intent(Intent.ACTION_OPEN_DOCUMENT);
            i.setType("audio/*"); i.addCategory(Intent.CATEGORY_OPENABLE);
            startActivityForResult(i, 10);
        });
        btnGrabar.setOnClickListener(v -> grabar());
        btnEscuchar.setOnClickListener(v -> escuchar());
        btnDescargar.setOnClickListener(v -> descargar());
        btnCompartir.setOnClickListener(v -> compartir());
        descubrir();
    }

    /** Registro estable (phone-home): GET -> {base_url}; fallback a URL manual. */
    private void descubrir() {
        io.execute(() -> {
            String reg = getSharedPreferences("voicebox", MODE_PRIVATE)
                .getString("registry_url", DEFAULT_REGISTRY);
            if (reg != null && reg.endsWith("/registro.json"))
                reg = reg.substring(0, reg.length() - ".json".length());
            if (reg != null && reg.startsWith("http")) {
                try {
                    HttpURLConnection c = (HttpURLConnection) new URL(reg).openConnection();
                    c.setConnectTimeout(10000); c.setReadTimeout(15000);
                    String r = leer(c);
                    if (c.getResponseCode() < 400) {
                        JSONObject o = new JSONObject(r);
                        String nueva = o.optString("base_url",
                            o.optString("url", o.optString("tunnel_url", "")));
                        if (nueva.startsWith("http")) {
                            nueva = nueva.replaceAll("/+$", "");
                            getSharedPreferences("voicebox", MODE_PRIVATE).edit()
                                .putString("base_url", nueva).apply();
                            final String nn = nueva;
                            ui.post(() -> etUrl.setText(nn));
                            estado("🟢 Servicio descubierto vía registro: " + nueva);
                        }
                    }
                } catch (Exception e) {
                    estado("🟡 Registro no respondió (" + e.getMessage() + "); uso la URL manual de Ajustes.");
                }
            }
            cargarVoces();
        });
    }

    private void pintarVoces() {
        List<String> nombres = new ArrayList<>();
        for (String[] v : voces) nombres.add(v[1]);
        ui.post(() -> spVoces.setAdapter(new ArrayAdapter<>(this,
            android.R.layout.simple_spinner_dropdown_item, nombres)));
    }

    // ---------- red ----------
    private HttpURLConnection conn(String path, String method) throws Exception {
        HttpURLConnection c = (HttpURLConnection) new URL(base() + path).openConnection();
        c.setRequestMethod(method); c.setConnectTimeout(20000); c.setReadTimeout(120000);
        String tok = getSharedPreferences("voicebox", MODE_PRIVATE).getString("bearer_token", "");
        if (tok != null && !tok.isEmpty()) c.setRequestProperty("Authorization", "Bearer " + tok);
        return c;
    }
    private String leer(HttpURLConnection c) throws Exception {
        InputStream in = c.getResponseCode() < 400 ? c.getInputStream() : c.getErrorStream();
        if (in == null) return "";
        ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] buf = new byte[8192]; int n;
        while ((n = in.read(buf)) > 0) o.write(buf, 0, n);
        return o.toString("UTF-8");
    }
    private JSONObject json(String path, String method, JSONObject body) throws Exception {
        HttpURLConnection c = conn(path, method);
        if (body != null) {
            c.setDoOutput(true); c.setRequestProperty("Content-Type", "application/json");
            c.getOutputStream().write(body.toString().getBytes(StandardCharsets.UTF_8));
        }
        String r = leer(c);
        if (c.getResponseCode() >= 400) throw new Exception("HTTP " + c.getResponseCode() + ": " + r);
        return r.trim().isEmpty() ? new JSONObject() : new JSONObject(r);
    }

    private void cargarVoces() {
        io.execute(() -> {
            ocupado(true);
            try {
                HttpURLConnection c = conn("/voices", "GET");
                String r = leer(c);
                if (c.getResponseCode() >= 400) throw new Exception("HTTP " + c.getResponseCode());
                JSONArray arr = r.trim().startsWith("[") ? new JSONArray(r)
                    : new JSONObject(r).optJSONArray("voices");
                List<String[]> nuevas = new ArrayList<>();
                Set<String> ids = new HashSet<>();
                if (arr != null) for (int i = 0; i < arr.length(); i++) {
                    JSONObject o = arr.optJSONObject(i);
                    String[] v = o != null ? new String[]{
                        o.optString("voice_id", o.optString("id", "default")),
                        o.optString("name", o.optString("nombre", "Voz " + (i + 1)))}
                        : new String[]{arr.optString(i), arr.optString(i)};
                    if (ids.add(v[0])) nuevas.add(v); // sin duplicar ids (default incluida)
                }
                if (!ids.contains("default"))
                    nuevas.add(0, new String[]{"default", "Voz por defecto"});
                voces.clear(); voces.addAll(nuevas); pintarVoces();
                int clonadas = 0;
                for (String[] v : voces) if (!v[0].equals("default")) clonadas++;
                estado("🟢 Conectado. " + clonadas + " voz(es) clonada(s) disponibles.");
            } catch (Exception e) {
                estado("🔴 Sin conexión con " + base() + " (" + e.getMessage()
                    + "). Revisa la URL en Ajustes o espera a que el kernel de Kaggle esté vivo.");
            } finally { ocupado(false); }
        });
    }

    private void generar() {
        String texto = etTexto.getText().toString().trim();
        if (texto.isEmpty()) { estado("⚠ Escribe primero el texto."); return; }
        int sel = Math.max(0, spVoces.getSelectedItemPosition());
        String voiceId = sel < voces.size() ? voces.get(sel)[0] : "default";
        io.execute(() -> {
            ocupado(true); estado("⏳ Enviando a la cola GPU de Kaggle…");
            try {
                JSONObject resp = json("/tts", "POST",
                    new JSONObject().put("text", texto).put("voice_id", voiceId));
                String jobId = resp.optString("job_id", resp.optString("id", ""));
                String audioUrl = resp.optString("audio_url", "");
                long inicio = System.currentTimeMillis();
                while (audioUrl.isEmpty() && !jobId.isEmpty()) {
                    if (System.currentTimeMillis() - inicio > 10 * 60 * 1000)
                        throw new Exception("tiempo de espera agotado (10 min)");
                    Thread.sleep(3000);
                    JSONObject j = json("/jobs/" + URLEncoder.encode(jobId, "UTF-8"), "GET", null);
                    String st = j.optString("status", "");
                    estado("⏳ Estado: " + (st.isEmpty() ? "en cola" : st) + "…");
                    if (st.equalsIgnoreCase("error") || st.equalsIgnoreCase("failed"))
                        throw new Exception(j.optString("error", "el servidor reportó un error"));
                    audioUrl = j.optString("audio_url", "");
                    if (audioUrl.isEmpty() && (st.equalsIgnoreCase("done") || st.equalsIgnoreCase("completed")))
                        audioUrl = "/audio/" + jobId + ".wav";
                }
                if (audioUrl.isEmpty()) throw new Exception("respuesta sin audio");
                String url = audioUrl.startsWith("http") ? audioUrl : base() + (audioUrl.startsWith("/") ? "" : "/") + audioUrl;
                estado("⬇ Descargando audio…");
                File dir = new File(getCacheDir(), "audios"); dir.mkdirs();
                String ext = url.contains(".mp3") ? ".mp3" : url.contains(".m4a") ? ".m4a" : ".wav";
                audioGenerado = new File(dir, "voicebox-" + System.currentTimeMillis() + ext);
                HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
                c.setConnectTimeout(20000); c.setReadTimeout(120000);
                String tok2 = getSharedPreferences("voicebox", MODE_PRIVATE).getString("bearer_token", "");
                if (tok2 != null && !tok2.isEmpty()) c.setRequestProperty("Authorization", "Bearer " + tok2);
                try (InputStream in = c.getInputStream(); FileOutputStream out = new FileOutputStream(audioGenerado)) {
                    byte[] buf = new byte[8192]; int n; while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                }
                if (audioGenerado.length() < 100) throw new Exception("audio vacío");
                ui.post(() -> { btnEscuchar.setEnabled(true); btnDescargar.setEnabled(true); btnCompartir.setEnabled(true); });
                estado("🟢 ¡Voz generada! Pulsa Escuchar.");
                ui.post(this::escuchar);
            } catch (Exception e) { estado("🔴 Error generando: " + e.getMessage()); }
            finally { ocupado(false); }
        });
    }

    private void crearVoz() {
        String nombre = etNombreVoz.getText().toString().trim();
        if (nombre.isEmpty()) { estado("⚠ Ponle nombre a la voz."); return; }
        if (muestraArchivo == null || !muestraArchivo.exists()) { estado("⚠ Sube o graba una muestra primero."); return; }
        io.execute(() -> {
            ocupado(true); estado("⏳ Subiendo muestra y clonando voz…");
            try {
                String boundary = "----voicebox" + System.currentTimeMillis();
                HttpURLConnection c = conn("/voices", "POST");
                c.setDoOutput(true);
                c.setRequestProperty("Content-Type", "multipart/form-data; boundary=" + boundary);
                try (OutputStream out = c.getOutputStream()) {
                    out.write(("--" + boundary + "\r\nContent-Disposition: form-data; name=\"name\"\r\n\r\n"
                        + nombre + "\r\n").getBytes(StandardCharsets.UTF_8));
                    out.write(("--" + boundary + "\r\nContent-Disposition: form-data; name=\"file\"; filename=\""
                        + muestraNombre + "\"\r\nContent-Type: audio/*\r\n\r\n").getBytes(StandardCharsets.UTF_8));
                    try (FileInputStream in = new FileInputStream(muestraArchivo)) {
                        byte[] buf = new byte[8192]; int n; while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                    }
                    out.write(("\r\n--" + boundary + "--\r\n").getBytes(StandardCharsets.UTF_8));
                }
                String r = leer(c);
                if (c.getResponseCode() >= 400) throw new Exception("HTTP " + c.getResponseCode() + ": " + r);
                estado("🟢 Voz «" + nombre + "» creada. Actualizando lista…");
                cargarVoces();
            } catch (Exception e) { estado("🔴 Error creando voz: " + e.getMessage()); }
            finally { ocupado(false); }
        });
    }

    // ---------- muestra: subir / grabar ----------
    @Override protected void onActivityResult(int req, int res, Intent data) {
        super.onActivityResult(req, res, data);
        if (req == 10 && res == Activity.RESULT_OK && data != null && data.getData() != null) {
            Uri uri = data.getData();
            io.execute(() -> {
                try {
                    File dir = new File(getCacheDir(), "audios"); dir.mkdirs();
                    muestraArchivo = new File(dir, "muestra-" + System.currentTimeMillis() + ".audio");
                    try (InputStream in = getContentResolver().openInputStream(uri);
                         FileOutputStream out = new FileOutputStream(muestraArchivo)) {
                        byte[] buf = new byte[8192]; int n; while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                    }
                    muestraNombre = muestraArchivo.getName();
                    ui.post(() -> tvMuestra.setText("Muestra lista: " + (muestraArchivo.length() / 1024) + " KB"));
                } catch (Exception e) { estado("🔴 No se pudo leer el audio: " + e.getMessage()); }
            });
        }
    }

    private void grabar() {
        if (grabando) {
            try { recorder.stop(); } catch (Exception ignored) {}
            recorder.release(); recorder = null; grabando = false;
            btnGrabar.setText("● Grabar");
            tvMuestra.setText("Grabación lista: " + (muestraArchivo.length() / 1024) + " KB");
            return;
        }
        if (ContextCompat.checkSelfPermission(this, Manifest.permission.RECORD_AUDIO)
                != PackageManager.PERMISSION_GRANTED) {
            ActivityCompat.requestPermissions(this, new String[]{Manifest.permission.RECORD_AUDIO}, 20);
            estado("Acepta el permiso de micrófono y pulsa Grabar otra vez."); return;
        }
        try {
            File dir = new File(getCacheDir(), "audios"); dir.mkdirs();
            muestraArchivo = new File(dir, "muestra-" + System.currentTimeMillis() + ".m4a");
            muestraNombre = muestraArchivo.getName();
            recorder = new MediaRecorder();
            recorder.setAudioSource(MediaRecorder.AudioSource.MIC);
            recorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
            recorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
            recorder.setOutputFile(muestraArchivo.getAbsolutePath());
            recorder.prepare(); recorder.start(); grabando = true;
            btnGrabar.setText("■ Detener");
            tvMuestra.setText("Grabando… habla claro 10–30 segundos y pulsa Detener.");
        } catch (Exception e) { estado("🔴 No se pudo grabar: " + e.getMessage()); }
    }

    // ---------- escuchar / descargar / compartir ----------
    private void escuchar() {
        if (audioGenerado == null) return;
        try {
            if (player != null) { player.release(); }
            player = new MediaPlayer();
            player.setDataSource(audioGenerado.getAbsolutePath());
            player.prepare(); player.start();
            estado("🔊 Reproduciendo…");
        } catch (Exception e) { estado("🔴 No se pudo reproducir: " + e.getMessage()); }
    }
    private void descargar() {
        if (audioGenerado == null) return;
        io.execute(() -> {
            try {
                ContentValues v = new ContentValues();
                v.put(MediaStore.Downloads.DISPLAY_NAME, audioGenerado.getName());
                v.put(MediaStore.Downloads.MIME_TYPE, "audio/*");
                Uri uri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                try (InputStream in = new FileInputStream(audioGenerado);
                     OutputStream out = getContentResolver().openOutputStream(uri)) {
                    byte[] buf = new byte[8192]; int n; while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                }
                estado("🟢 Guardado en Descargas: " + audioGenerado.getName());
            } catch (Exception e) { estado("🔴 Error descargando: " + e.getMessage()); }
        });
    }
    private void compartir() {
        if (audioGenerado == null) return;
        Uri uri = FileProvider.getUriForFile(this, "mx.inea.voicebox.files", audioGenerado);
        Intent i = new Intent(Intent.ACTION_SEND);
        i.setType("audio/*"); i.putExtra(Intent.EXTRA_STREAM, uri);
        i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
        startActivity(Intent.createChooser(i, "Compartir audio Voicebox"));
    }
}
