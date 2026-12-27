# Despliegue en Raspberry Pi 5 (.80) con Hailo-8L

Sistema operativo usado en producción desde 2026-12-27: worker FastAPI
(`ml_target/`) con HEFs compilados para **hailo8l** (zoo v2.18.0), sirviendo en
el puerto 3004 de la Pi como ML de Immich v4.

## Modelos (HEFs hailo8l, zoo v2.18.0)

| archivo | uso |
|---|---|
| `scrfd_2.5g.hef` | detección facial |
| `arcface_r50.hef` | embeddings faciales |
| `tinyclip_vit_39m_16_text_19m_yfcc15m_image_encoder.hef` | CLIP imagen |
| `tinyclip_vit_39m_16_text_19m_yfcc15m_text_encoder.hef` | CLIP texto |
| `paddle_ocr_v5_mobile_detection.hef` | OCR detección |
| `paddle_ocr_v5_mobile_recognition.hef` | OCR reconocimiento |

Descarga: `https://hailo-model-zoo.s3.eu-west-2.amazonaws.com/ModelZoo/Compiled/v2.18.0/hailo8l/<archivo>`

Además, en `models/`: `tinyclip_text_weights.npz` (extraer con
`HAILORT_VERSION=<ver> ./scripts/extract_tinyclip_weights.sh`) y
`bpe_simple_vocab_16e6.txt.gz` (vocab BPE del tokenizer CLIP, de open_clip).

## Build

El base image se construye desde los ficheros HailoRT 4.23.0 ya instalados en
el host (el repo no commitea los paquetes):

```bash
# en la Pi, con hailort 4.23.0 instalado
{ dpkg -L hailort | while read f; do [ -f "$f" ] && echo "$f"; done
  echo /usr/lib/python3/dist-packages/hailo_platform
  echo /usr/lib/python3/dist-packages/hailo.cpython-313-aarch64-linux-gnu.so
  echo $HOME/.local/lib/python3.13/site-packages/numpy
  echo $HOME/.local/lib/python3.13/site-packages/numpy-1.26.4.dist-info
} | tar -cf hf.tar -T -
mkdir hf-files && tar -xf hf.tar -C hf-files && rm -rf hf-files/lib
docker build -f Dockerfile.base -t hailo-base:v4.23.0 .
docker build -f Dockerfile.immich-ml-hailo --build-arg HAILORT_VERSION=4.23.0 -t immich-ml-hailo-pc .
```

Notas:
- `numpy<2` no tiene rueda aarch64 en el índice para py3.13; se copia el del
  host (~/.local) a `/usr/lib/python3/dist-packages` en Dockerfile.base.
- El tar no puede ir como `COPY hf.tar /` (buildkit no lo extrae); se extrae a
  `hf-files/` y se copia el directorio, quitando el `lib/` top-level (en
  trixie es symlink a `usr/lib` y COPY falla).
- HAILORT_VERSION debe coincidir con el módulo kernel `hailo_pci` del host.

## Run

```bash
docker run -d --name immich-ml-hailo-pc --restart unless-stopped \
  --device /dev/hailo0 -p 3004:3003 immich-ml-hailo-pc
```

Immich (swarm en .105) apunta `MACHINE_LEARNING_URL=http://192.168.0.80:3004`.

## Verificación

```bash
curl -s http://192.168.0.80:3004/ping
curl -s -X POST http://192.168.0.80:3004/predict \
  -F 'entries={"facial-recognition":{}}' -F image=@foto.jpg
```

Medido el 2026-12-27 con foto real 1600x900: 2 caras, det 39 ms, rec 66 ms,
total 853 ms, embeddings no vacíos.