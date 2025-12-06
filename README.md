# ProMapGrid - Projection Mapping Calibration Tool

**ProMapGrid** is a Python tool that quickly generates "calibration grid images" essential for projection mapping, with customizable resolution and cell count.

It outputs 5 types of patterns optimized for warping (geometric correction), focus adjustment, and aspect ratio verification to meet on-site needs.

## Features

- **Fully Customizable**: Freely set resolution (1920x1080, 4K, custom) and row/column counts.
- **5 Practical Patterns**:
  1. **Color Blocks**: Check color and placement (ring-shaped color gradient).
  2. **Line Grid**: White line grid for geometric correction (warping).
  3. **Checkerboard**: Check focus, contrast, and black level.
  4. **Circle Grid**: Check aspect ratio (vertical/horizontal distortion).
  5. **Circle + Subdivisions**: Subdivided grid for detailed mesh adjustment.
- **Address Display**: Automatically assigns Excel-style labels like `A0`, `B1` to each cell for easy position identification.
- **Interactive Interface**: Simple operation - just run the command and answer the prompts.

<div style="display:flex; flex-wrap:nowrap; overflow-x:auto; gap:40px;">
<img width="180" alt="grid_640x360_10x10_blocks" src="https://github.com/user-attachments/assets/b9f656f4-7113-4883-b52e-d3b404794677" />
<img width="180" alt="grid_640x360_10x10_lines" src="https://github.com/user-attachments/assets/45f8f291-2b12-4077-863a-fbd1d46a88c8" />
<img width="180" alt="grid_640x360_10x10_checker" src="https://github.com/user-attachments/assets/a58737f2-cd78-4963-b9f9-b32d204e8827" />
<img width="180" alt="grid_640x360_10x10_circles" src="https://github.com/user-attachments/assets/2916f5a5-458c-4ecf-b131-ed526bdcefdf" />
<img width="180" alt="grid_640x360_10x10_subdiv" src="https://github.com/user-attachments/assets/0adacf97-2ac1-4645-892d-c79e1f2cc834" />
</div>

## Requirements

- Python 3.x
- Pillow (Python Imaging Library)

## Installation

1. Clone or download this repository.
2. Install the required library.

```bash
pip install pillow
```

## Usage

Run the script in your terminal (or command prompt).

```bash
python pattern_generator.py
```

When executed, you will be prompted for the following settings in interactive mode (press Enter without input to apply default values).

1. **Pattern type** (Select 1-5)
2. **Image width** (e.g., 1920)
3. **Image height** (e.g., 1080)
4. **Number of rows** (e.g., 10)
5. **Number of columns** (e.g., 10)
6. **Save filename**

### Output Example

An image file like `grid_1920x1080_10x10_subdiv.png` will be generated.

## Pattern Details

|  No   | Pattern Name     | Use Case          | Description                                                                                                               |
| :---: | :--------------- | :---------------- | :------------------------------------------------------------------------------------------------------------------------ |
| **1** | **Color Blocks** | Initial alignment | Colors change from outside to inside (red → blue → green...). For confirming projection surface and image correspondence. |
| **2** | **Line Grid**    | Warping           | White lines on black background. Standard pattern for correcting grid distortion.                                         |
| **3** | **Checkerboard** | Focus             | Black and white checkerboard pattern. Ideal for lens focusing and contrast adjustment.                                    |
| **4** | **Circle Grid**  | Aspect ratio      | Draws perfect circles. Verify that the image is not stretched horizontally or vertically.                                 |
| **5** | **Subdivisions** | Detail adjustment | Displays finer grids and center lines within cells. For precise mesh correction.                                          |

## (Tips) Converting to Video File

If you want to convert the generated image into test video material (e.g., 10-second loop), we recommend using `ffmpeg`.

```bash
# Example command to convert generated image to 10-second MP4 video (H.264)
ffmpeg -loop 1 -i input_grid.png -c:v libx264 -t 10 -pix_fmt yuv420p -r 30 output_video.mp4
```

- `-pix_fmt yuv420p`: Ensures compatibility with QuickTime and media servers.
- `-r 30`: Fixes the frame rate at 30fps.

## License

This project is open source and available under the MIT License.

---

# ProMapGrid - プロジェクションマッピング調整ツール（日本語）

**ProMapGrid** は、プロジェクションマッピングの現場で必須となる「調整用グリッド画像」を、好きな解像度・セル数ですばやく生成できる Python ツールです。

現場のニーズに合わせて、ワーピング（幾何学補正）、フォーカス合わせ、アスペクト比確認などに最適な 5 種類のパターンを出力できます。

## 特徴

- **完全カスタマイズ可能**: 解像度（1920x1080, 4K, カスタム）、行数・列数を自由に設定可能。
- **5 つの実用的なパターン**:
  1.  **Color Blocks**: 色味と配置の確認（リング状のカラーグラデーション）。
  2.  **Line Grid**: 幾何学補正（ワーピング）用の白線グリッド。
  3.  **Checkerboard**: フォーカス、コントラスト、黒浮きの確認。
  4.  **Circle Grid**: アスペクト比（縦横の伸び）の確認。
  5.  **Circle + Subdivisions**: 詳細なメッシュ調整用の細分割グリッド。
- **アドレス表示**: 各セルに `A0`, `B1` といった Excel 風のラベルを自動付与し、位置特定を容易にします。
- **対話式インターフェース**: コマンドを実行して質問に答えるだけの簡単操作。

## 必要要件

- Python 3.x
- Pillow (Python Imaging Library)

## インストール

1.  このリポジトリをクローンまたはダウンロードします。
2.  必要なライブラリをインストールします。

```bash
pip install pillow
```

## 使い方

ターミナル（またはコマンドプロンプト）でスクリプトを実行します。

```bash
python pattern_generator.py
```

実行すると、対話モードで以下の設定を聞かれます（何も入力せず Enter を押すとデフォルト値が適用されます）。

1.  **パターンの種類** (1〜5 を選択)
2.  **画像の幅** (例: 1920)
3.  **画像の高さ** (例: 1080)
4.  **行数** (例: 10)
5.  **列数** (例: 10)
6.  **保存ファイル名**

### 出力例

`grid_1920x1080_10x10_subdiv.png` のような画像ファイルが生成されます。

## 収録パターン詳細

|  No   | パターン名       | 用途           | 特徴                                                                  |
| :---: | :--------------- | :------------- | :-------------------------------------------------------------------- |
| **1** | **Color Blocks** | 初期位置合わせ | 外側から内側へ色が変化（赤 → 青 → 緑...）。投影面と映像の対応確認に。 |
| **2** | **Line Grid**    | ワーピング     | 黒背景に白いライン。グリッドの歪みを補正する際の標準的なパターン。    |
| **3** | **Checkerboard** | フォーカス     | 白黒の市松模様。レンズのピント合わせやコントラスト調整に最適。        |
| **4** | **Circle Grid**  | アスペクト比   | 正円を描画。映像が横長・縦長に引き伸ばされていないかを確認。          |
| **5** | **Subdivisions** | 詳細調整       | セル内にさらに細かいグリッドと中心線を表示。精密なメッシュ補正用。    |

## (Tips) 動画ファイルへの変換

生成した画像をテスト用の動画素材（10 秒ループなど）にしたい場合は、`ffmpeg` を使用することをお勧めします。

```bash
# 生成した画像を10秒のMP4動画(H.264)に変換するコマンド例
ffmpeg -loop 1 -i input_grid.png -c:v libx264 -t 10 -pix_fmt yuv420p -r 30 output_video.mp4
```

- `-pix_fmt yuv420p`: QuickTime やメディアサーバーでの互換性を確保します。
- `-r 30`: フレームレートを 30fps に固定します。

## License

This project is open source and available under the MIT License.
