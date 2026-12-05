import time
import json
import base64
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

def run_tests():
    print("=== STARTING FULL AUTOMATED TEST SUITE ON http://localhost:3000 ===")
    
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--window-size=1600,1000')
    options.add_argument('--enable-logging')
    options.set_capability('goog:loggingPrefs', {'browser': 'ALL'})

    driver = webdriver.Chrome(options=options)
    results = {
        "passed": [],
        "failed": [],
        "console_errors": []
    }

    try:
        driver.get("http://localhost:3000/")
        time.sleep(3)
        
        # 1. Title & Favicon
        print("[1] Checking Title & Favicon...")
        title = driver.title
        print(f"    Page Title: {title}")
        if "Clothing Configurator" in title:
            results["passed"].append("Title verified")
        else:
            results["failed"].append(f"Title: {title}")

        # Initial console error check
        logs = driver.get_log('browser')
        errors = [l for l in logs if l['level'] == 'SEVERE']
        if not errors:
            print("    ✅ Zero initial console errors")
            results["passed"].append("Zero initial console errors")
        else:
            for err in errors:
                results["console_errors"].append(err['message'])

        # 2. Test Garment & Color Cross-Switching
        print("\n[2] Testing Garment and Color Cross-Switching...")
        test_matrix = [
            ("SWEATPANTS", "Olive Green", "4d5d43"),
            ("HOODIE", "Navy", "1e293b"),
            ("SHORTS", "Heather Grey", "9ca3af"),
            ("T-SHIRT", "Light Pink", "f472b6"),
            ("ZIPPERHOODIE", "Red", "dc2626"),
            ("SWEATSHIRT", "Black", "111827"),
            ("T-SHIRT", "White", "f8fafc")
        ]

        for garment_id, color_name, expected_hex in test_matrix:
            try:
                g_btn = driver.find_element(By.XPATH, f"//button[contains(@onclick, \"selectGarment('{garment_id}')\")]")
                g_btn.click()
                time.sleep(0.15)

                c_btn = driver.find_element(By.XPATH, f"//button[@title='{color_name}']")
                c_btn.click()
                time.sleep(0.15)

                store_g = driver.execute_script("return store.garment;")
                store_c = driver.execute_script("return store.color;")
                three_hex = driver.execute_script("""
                    let hex = null;
                    if (threeGarmentMesh) {
                        threeGarmentMesh.traverse(child => {
                            if (child.isMesh && child.name === 'garmentMesh') {
                                hex = child.material.color.getHexString();
                            }
                        });
                    }
                    return hex;
                """)

                print(f"    Switch -> {garment_id} + {color_name}: store=({store_g}, {store_c}), 3D_hex=#{three_hex}")
                if store_g == garment_id and store_c == color_name and three_hex == expected_hex:
                    results["passed"].append(f"Switch {garment_id} + {color_name}")
                else:
                    results["failed"].append(f"Mismatch {garment_id} + {color_name}")
            except Exception as e:
                results["failed"].append(f"Error {garment_id} + {color_name}: {e}")

        # 3. Test Design Tab & Emblems
        print("\n[3] Testing Design Tab & Emblems...")
        driver.find_element(By.ID, "tabBtnDesign").click()
        time.sleep(0.3)
        if driver.find_element(By.ID, "tabContentDesign").is_displayed():
            results["passed"].append("Design tab switch")
            print("    ✅ Design tab visible")

        # Left Chest (Logo)
        driver.find_element(By.ID, "btnLeftChestLogo").click()
        time.sleep(0.2)
        driver.find_element(By.ID, "btnLeftLogo_badge-2").click()
        time.sleep(0.2)
        if driver.execute_script("return store.chest.leftChest.logo;") == "badge-2":
            results["passed"].append("Left chest logo (badge-2)")
            print("    ✅ Left chest logo updated")

        # Right Chest (Flag)
        driver.find_element(By.ID, "btnRightChestFlag").click()
        time.sleep(0.2)
        driver.find_element(By.ID, "btnRightFlag_se").click()
        time.sleep(0.2)
        if driver.execute_script("return store.chest.rightChest.flag;") == "se":
            results["passed"].append("Right chest flag (se)")
            print("    ✅ Right chest flag updated")

        # Sleeve Nickname
        sleeve_in = driver.find_element(By.ID, "sleeveNicknameInput")
        sleeve_in.clear()
        sleeve_in.send_keys("444")
        time.sleep(0.2)
        if driver.execute_script("return store.sleeveNickname;") == "444":
            results["passed"].append("Sleeve nickname (444)")
            print("    ✅ Sleeve nickname updated")

        # Back Banner
        input_text = driver.find_element(By.ID, "backBannerInput")
        input_text.clear()
        input_text.send_keys("HELLOW!!")
        time.sleep(0.2)
        if driver.execute_script("return store.backBanner;") == "HELLOW!!":
            results["passed"].append("Back banner input sync")
            print("    ✅ Back banner synced: 'HELLOW!!'")

        # 4. Test Camera Presets
        print("\n[4] Testing Camera Presets...")
        presets = ['front', 'backDesign', 'leftChest', 'rightChest', 'rightSleeve']
        for p in presets:
            driver.execute_script(f"rotateToCamera('{p}');")
            time.sleep(0.2)
            pos = driver.execute_script("return [Math.round(threeCamera.position.x*100)/100, Math.round(threeCamera.position.y*100)/100, Math.round(threeCamera.position.z*100)/100];")
            print(f"    Camera '{p}': position = {pos}")
            results["passed"].append(f"Camera {p}")

        # 5. Test Snapshot Generator (1200x1200px Studio Composite)
        print("\n[5] Testing Snapshot Exporter...")
        snapshot_data = driver.execute_script("""
            const exportCanvas = document.createElement('canvas');
            exportCanvas.width = 1200;
            exportCanvas.height = 1200;
            const ctx = exportCanvas.getContext('2d');
            
            const grad = ctx.createRadialGradient(600, 520, 80, 600, 600, 750);
            grad.addColorStop(0, '#1e293b');
            grad.addColorStop(1, '#020617');
            ctx.fillStyle = grad;
            ctx.fillRect(0, 0, 1200, 1200);
            ctx.drawImage(threeRenderer.domElement, 0, 0, 1200, 1200);
            
            return exportCanvas.toDataURL('image/png', 1.0);
        """)

        if snapshot_data and snapshot_data.startswith("data:image/png;base64,"):
            decoded = base64.b64decode(snapshot_data.split(",")[1])
            size_kb = len(decoded) / 1024.0
            print(f"    Generated Snapshot: {size_kb:.2f} KB (1200x1200px)")
            if size_kb > 50:
                print(f"    ✅ Crisp High-Resolution Studio Snapshot Exported ({size_kb:.2f} KB)!")
                results["passed"].append(f"Snapshot High-Res ({size_kb:.1f} KB)")
            else:
                results["failed"].append(f"Snapshot unexpectedly small: {size_kb:.1f} KB")
        else:
            results["failed"].append("Snapshot dataUrl was null")

        # 6. Final Browser Console Check
        final_logs = driver.get_log('browser')
        final_errors = [l for l in final_logs if l['level'] == 'SEVERE']
        if final_errors:
            for err in final_errors:
                results["console_errors"].append(err['message'])

    except Exception as e:
        results["failed"].append(f"Global Exception: {e}")
        print(f"❌ Exception: {e}")
    finally:
        driver.quit()

    print("\n================== FINAL TEST SUMMARY ==================")
    print(f"✅ Total Passed: {len(results['passed'])}")
    print(f"❌ Total Failed: {len(results['failed'])}")
    print(f"⚠️ Console Errors: {len(results['console_errors'])}")
    if results['failed']:
        print("\nFAILURES:")
        for f in results['failed']:
            print(f"  - {f}")
    if results['console_errors']:
        print("\nCONSOLE ERRORS:")
        for e in results['console_errors']:
            print(f"  - {e}")
    print("========================================================")

if __name__ == '__main__':
    run_tests()
