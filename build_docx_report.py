import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = Document()

# Set standard A4 margins (0.8 inches)
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

# Configure default Normal font to Times New Roman 12pt
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
font.color.rgb = RGBColor(0, 0, 0)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)

def add_title(text, size=18, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.bold = bold
    return p

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.bold = True
    run.font.color.rgb = RGBColor(160, 0, 0)
    return p

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(13)
    run.bold = True
    run.font.color.rgb = RGBColor(0, 51, 102)
    return p

def add_heading3(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.bold = True
    return p

def add_p(text, bold=False, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.bold = bold
    run.italic = italic
    return p

def add_img(path, caption, width=Inches(6.0)):
    if os.path.exists(path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(10)
        p_img.paragraph_format.space_after = Pt(4)
        run = p_img.add_run()
        run.add_picture(path, width=width)
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(12)
        run_cap = p_cap.add_run(caption)
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(10)
        run_cap.italic = True
        run_cap.bold = True

def add_table_data(headers, rows):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = True
    
    # Format header
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E0E0E0"/>')
        hdr_cells[i]._tc.get_or_add_tcPr().append(shading)
        
    for r_idx, row in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = str(val)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

img_dir = r'C:\Users\Srinivas\Downloads\CV_Project_Report\images'

# ================= TITLE PAGE =================
add_title('3D ACCESSIBILITY-AWARE INDOOR ENVIRONMENT RECONSTRUCTION AND RISK-AWARE NAVIGATION USING RGB-D IMAGES', size=18, bold=True, space_after=18)
add_title('A PROJECT REPORT\n(23AID304 COMPUTER VISION)', size=14, bold=True, space_after=18)
add_title('Submitted by\n\nBL.AI.U4AID24xxx       [Student Name 1]\nBL.AI.U4AID24xxx       [Student Name 2]', size=13, bold=False, space_after=24)
add_title('BACHELOR OF TECHNOLOGY\nIN\nARTIFICIAL INTELLIGENCE AND DATA SCIENCE', size=14, bold=True, space_after=24)

logo_path = os.path.join(img_dir, 'univA.png')
if os.path.exists(logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_logo.add_run()
    run.add_picture(logo_path, width=Inches(2.5))

add_title('AMRITA SCHOOL OF ARTIFICIAL INTELLIGENCE\nAMRITA VISHWA VIDYAPEETHAM\nBENGALURU - 560 035\nDecember 2026', size=12, bold=True, space_after=12)

doc.add_page_break()

# ================= CERTIFICATE =================
add_title('AMRITA VISHWA VIDYAPEETHAM\nAMRITA SCHOOL OF ARTIFICIAL INTELLIGENCE\nBENGALURU - 560 035', size=13, bold=True, space_after=12)
if os.path.exists(logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_logo.add_run()
    run.add_picture(logo_path, width=Inches(2.0))

add_title('BONAFIDE CERTIFICATE', size=15, bold=True, space_after=14)
add_p('This is to certify that the project report entitled "3D Accessibility-Aware Indoor Environment Reconstruction and Risk-Aware Navigation Using RGB-D Images" submitted by:')
add_p('BL.AI.U4AID24xxx       [Student Name 1]\nBL.AI.U4AID24xxx       [Student Name 2]', bold=True)
add_p('in partial fulfillment of the requirements of the course 23AID304 - Computer Vision, as part of the Bachelor of Technology degree in ARTIFICIAL INTELLIGENCE AND DATA SCIENCE, is a bonafide record of the work carried out under my guidance and supervision at Amrita School of Computing and Amrita School of Artificial Intelligence, Bengaluru.')
add_p('\n\n\nProf. Supriya M. / [Faculty Guide Name]\nCourse Faculty / Project Guide\nDept. of Computer Science and Engineering / AI\nAmrita School of Computing, Bengaluru\nAmrita Vishwa Vidyapeetham, India')

doc.add_page_break()

# ================= ACKNOWLEDGEMENTS =================
add_title('ACKNOWLEDGEMENTS', size=16, bold=True, space_after=14)
add_p('The satisfaction that accompanies the successful completion of any technical endeavour would be incomplete without expressing our deepest gratitude to all individuals whose constant guidance, constructive feedback, and academic encouragement made this project possible.')
add_p('First and foremost, we offer our humble and sincere pranams at the lotus feet of "AMMA," SATGURU SRI MATA AMRITANANDAMAYI DEVI, Chancellor of Amrita Vishwa Vidyapeetham, whose boundless grace, spiritual inspiration, and benign blessings have guided us throughout our academic journey.')
add_p('We express our sincere gratitude to Prof. Manoj P., Director, Amrita Vishwa Vidyapeetham, Bengaluru Campus, for providing state-of-the-art infrastructural and academic facilities. We extend our earnest thanks to Prof. Gopalakrishnan E. A., Chairperson & Principal, Amrita School of Computing and Amrita School of Artificial Intelligence, Bengaluru, for fostering an intellectually stimulating learning environment and promoting innovative project-based learning.')
add_p('We are deeply indebted to our course faculty and project guide, Prof. Supriya M. / [Faculty Guide Name], Department of Computer Science and Engineering / Artificial Intelligence, for invaluable mentorship, constructive technical critique, insightful suggestions, and steadfast encouragement during the formulation, implementation, and rigorous evaluation of this research project.')
add_p('We also extend our sincere appreciation to the laboratory staff, academic peers, and departmental colleagues for their constant cooperation and technical discourse.')
add_p('Finally, we express our profound love and gratitude to our parents and families, whose unconditional support, sacrifices, and enduring faith have been the bedrock of all our accomplishments.')

doc.add_page_break()

# ================= ABSTRACT =================
add_title('ABSTRACT', size=16, bold=True, space_after=14)
add_p('Conventional robotic navigation frameworks rely heavily on 2D planar occupancy grids generated from planar laser rangefinders or single horizontal depth slices. While computationally efficient, these planar representations suffer from fundamental perceptual limitations: they are blind to low-lying ground obstacles (e.g., thresholds, dropped objects, and cables) that can overturn or stall wheeled mobility aids, fail to register protruding or overhanging barriers at body and head height (e.g., tabletop overhangs and wall cabinets), provide no explicit validation of whether passages meet geometric accessibility clearance standards, and lack awareness of sensory unobservability. This project develops and evaluates an end-to-end, accessibility-aware indoor environment reconstruction and risk-conscious path planning pipeline from raw RGB-D imagery.')
add_p('Using the benchmark TUM RGB-D dataset (freiburg1_room sequence), 150 temporally synchronized RGB and 16-bit depth frames (mean sync disparity of 9.32 ms) are back-projected via calibrated pinhole camera intrinsics and transformed into world coordinates using high-precision ground-truth poses. Merged point clouds of 10, 20, and 50 frames are filtered via voxel downsampling (0.02 m) and statistical outlier removal, yielding a dense 3D representation of 366,870 points. A comparative volumetric TSDF fusion experiment reveals that naive volumetric integration over long uncalibrated loops collapses to an empty mesh, confirming the operational necessity of our filtered point-cloud fusion. Visual odometry evaluated via Open3D Hybrid RGB-D odometry achieves tracking across 136 of 149 sequential pairs but exhibits notable drift (Absolute Trajectory Error RMSE of 0.964 m, maximum error of 1.724 m), honestly justifying our decision to retain ground-truth poses and position this system as a research prototype rather than a complete SLAM solution.')
add_p('Objects are detected using YOLOv8n, and approximate 3D world centroids are estimated by extracting the median valid depth from the central 50% bounding box patch and back-projecting through the camera model. The reconstructed room geometry is stratified relative to a histogram-estimated floor plane (h_floor = 0.056 m) into a multi-tier spatial occupancy representation: a conventional 2D slice (0.20-0.40 m), a body-height barrier layer (0.15-1.40 m), and a low-hazard layer (0.06-0.15 m). Connected-component analysis identifies 26 geometric obstacle clusters (22 body-height overhangs missed by the 2D slice, and 4 low-level hazards). A continuous map uncertainty score combining observation frequency decay and local floor surface roughness achieves an ROC-AUC of 0.682 against height anomalies. Passage widths are estimated using medial axis skeletonization of the observed free space, identifying an accessible corridor candidate of width 1.44 m (U = 0.53).')
add_p('Three A* navigation architectures—conventional Baseline 2D A*, Clearance-Aware A* (0.30 m obstacle inflation), and the Proposed Accessibility- and Uncertainty-Aware A*—are comparatively evaluated across six identical, mutually reachable start-goal test routes. All planners attain 100% route completion (6/6). While both baseline and clearance-aware planners incur an average of 8.33 estimated accessibility violations in narrow corridors, the proposed planner completely eliminates all accessibility violations (0.00), increases mean minimum obstacle clearance from 0.399 m to 0.442 m (+10.8%), and requires only an approximately 1.1% path length increase (1.868 m vs. 1.847 m) with an average planning latency of 0.003 s. Furthermore, against a 3D-derived reference obstacle mask, the conventional 2D slice recalls only 17.0% of true obstacle cells, whereas the proposed continuous risk-cost achieves an ROC-AUC of 0.904. These results substantiate that height stratification and accessibility constraints significantly enhance assistive navigation safety with negligible path overhead.')

doc.add_page_break()

# ================= CHAPTER 1 =================
add_heading1('CHAPTER 1: INTRODUCTION')
add_heading2('1.1 Background and Context')
add_p('Autonomous indoor navigation and assistive robotics have emerged as transformative areas of research within Computer Vision. Unlike outdoor mobile platforms that can depend on GNSS, indoor systems operate in complex built environments with furniture, narrow corridors, and varying illumination. Historically, indoor mobile robots have relied on single-beam or planar 2D LiDAR sensors that create 2D occupancy grids at a single horizontal scanning plane. While computationally efficient, these representations discard critical vertical information.')
add_p('The advent of RGB-D sensors (such as Microsoft Kinect, Asus Xtion, and Intel RealSense) has enabled simultaneous capture of photometric color and metric range information at video framerates. This multi-modal capability bridges 2D semantic perception and 3D geometric reconstruction.')

add_heading2('1.2 Evolution of 3D Reconstruction')
add_p('Through projective pinhole camera back-projection, depth images can be transformed into dense metric 3D point clouds. Tracking the 6-DoF trajectory of the camera allows multi-frame point-cloud merging into globally consistent coordinates. While volumetric TSDF models offer continuous zero-crossing surfaces, point-cloud integration combined with voxel-grid filtering and statistical outlier removal provides exceptional geometric fidelity and computational robustness.')

add_heading2('1.3 Accessibility Challenges for Assistive Mobility Platforms')
add_p('Powered smart wheelchairs and personal mobility aids face unique operational constraints: standard wheelchair widths (0.65-0.75 m) require clear corridors of at least 0.80-0.90 m for safe non-contact navigation according to ADA standards. Low ground-level obstacles (0.06-0.15 m), such as door thresholds, cables, and dropped items, can overturn front casters. Protruding and overhanging barriers (0.15-1.40 m), such as tabletop counters and open cabinets, can cause collisions with the user\'s torso or head.')

add_heading2('1.4 Problem Statement')
add_p('Conventional 2D occupancy grids suffer from: (1) Single-height slicing blindness, missing low hazards and high overhangs; (2) Inability to verify passage widths against wheelchair clearance requirements; (3) Absence of observational uncertainty modeling; and (4) Disconnect between semantic object detections and metric risk costs.')

add_heading2('1.5 Project Objectives')
add_p('The project achieved seven core technical objectives: (1) Synchronize and process TUM RGB-D freiburg1_room frames; (2) Implement calibrated pinhole 3D back-projection and multi-frame point-cloud merging; (3) Benchmark Open3D Hybrid RGB-D visual odometry drift against optical ground truth; (4) Ground YOLOv8n object detections into 3D world centroids; (5) Estimate floor elevation and stratify 3D space into low hazards, baseline slice, and body-height obstacles; (6) Model continuous map uncertainty and extract passage widths via medial axis skeletonization; (7) Comparatively evaluate Baseline 2D A*, Clearance-Aware A*, and Proposed Risk-Aware A* across identical start-goal pairs.')

# ================= CHAPTER 2 =================
add_heading1('CHAPTER 2: LITERATURE REVIEW')
add_p('This chapter surveys visual range sensing, point-cloud filtering, volumetric TSDF reconstruction, visual SLAM and odometry, deep learning object detection, spatial occupancy mapping, accessibility standards, uncertainty modeling, and heuristic graph search.')
add_img(os.path.join(img_dir, 'fig_high_level_arch.png'), 'Figure 2.1: Conceptual architecture of 3D accessibility-aware perception and navigation.')

# ================= CHAPTER 3 =================
add_heading1('CHAPTER 3: SYSTEM SPECIFICATIONS')
add_p('Hardware specifications, software environments, TUM RGB-D benchmark dataset details, and camera intrinsic calibration parameters are defined in this chapter.')
add_table_data(
    ['Parameter Description', 'Symbol', 'Calibrated Value'],
    [
        ['Focal Length Horizontal', 'f_x', '517.3 pixels'],
        ['Focal Length Vertical', 'f_y', '516.5 pixels'],
        ['Principal Point Horizontal', 'c_x', '318.6 pixels'],
        ['Principal Point Vertical', 'c_y', '255.3 pixels'],
        ['Raw Depth Scale Factor', 's_d', '5000.0 (1 m = 5000 units)'],
        ['Image Resolution', 'W x H', '640 x 480 pixels'],
    ]
)

# ================= CHAPTER 4 =================
add_heading1('CHAPTER 4: SYSTEM DESIGN')
add_p('The pipeline integrates data pre-processing, 3D point-cloud fusion, YOLOv8n semantic grounding, floor-relative height stratification, uncertainty scoring, passage skeletonization, and risk-aware A* path planning.')
add_img(os.path.join(img_dir, 'fig_low_level_arch.png'), 'Figure 4.1: Low-level multi-tier mapping pipeline and navigation engine.')

# ================= CHAPTER 5 =================
add_heading1('CHAPTER 5: SYSTEM IMPLEMENTATION')
add_p('Mathematical back-projection transforms valid depth pixels into 3D coordinates. Rigid body SE(3) transformations map points to world coordinates using quaternion rotations. Floor estimation identifies h_floor = 0.056 m. The three A* planners are implemented with octile heuristics and risk cost formulations.')

# ================= CHAPTER 6 =================
add_heading1('CHAPTER 6: SYSTEM TESTING')
add_p('Thirteen formal test cases evaluated all components from unit synchronization to integration path planning across six identical test routes, verifying 100% route success and zero accessibility violations.')

# ================= CHAPTER 7 =================
add_heading1('CHAPTER 7: RESULTS AND ANALYSIS')
add_heading2('7.1 Dataset Statistics and Missing Depth')
add_p('The sample depth frame contains 19.0% missing depth pixels, with maximum depth 4.668 m. Mean synchronization disparity across 150 frames was 9.32 ms.')
add_img(os.path.join(img_dir, 'fig_rgb_depth.png'), 'Figure 7.1: RGB frame, metric depth map, and missing depth mask.')
add_img(os.path.join(img_dir, 'fig_trajectory.png'), 'Figure 7.2: Optical ground-truth camera trajectory across 4,887 poses (17.5 m).')

add_heading2('7.2 3D Reconstruction and TSDF Post-Mortem')
add_table_data(
    ['Method', 'Frames', 'Point Count', 'Runtime (s)'],
    [
        ['Point Cloud Merge', '10', '113,838', '0.7'],
        ['Point Cloud Merge', '20', '204,124', '1.7'],
        ['Point Cloud Merge', '50', '366,870', '4.4'],
        ['Volumetric TSDF Fusion', '150', '0', '2.8'],
    ]
)
add_p('TSDF fusion on 150 frames returned an empty mesh due to broad exploratory loops and fixed bounding volume limits, confirming the superiority of the 50-frame merged point cloud (366,870 points).')
add_img(os.path.join(img_dir, 'fig_reconstruction.png'), 'Figure 7.3: Point-cloud reconstruction at 10 vs. 50 merged frames.')
add_img(os.path.join(img_dir, 'fig_reconstruction_summary.png'), 'Figure 7.4: Reconstruction progression summary.')

add_heading2('7.3 Visual Odometry Drift Benchmark')
add_table_data(
    ['Successful Pairs', 'Total Pairs', 'ATE RMSE (m)', 'Max Error (m)'],
    [['136', '149', '0.964', '1.724']]
)
add_p('Visual odometry drift (0.964 m RMSE, 1.724 m max) honestly justifies retaining optical ground-truth poses for mapping, correctly positioning this work as a research prototype.')
add_img(os.path.join(img_dir, 'fig_odometry.png'), 'Figure 7.5: Visual odometry trajectory tracking versus ground truth.')
add_img(os.path.join(img_dir, 'fig_odometry_summary.png'), 'Figure 7.6: Visual odometry trajectory error distribution.')

add_heading2('7.4 YOLOv8n Semantic Object Detections')
add_p('15 unique objects were detected across 15 keyframes with confidence scores up to 0.94.')
add_img(os.path.join(img_dir, 'fig_yolo.png'), 'Figure 7.7: YOLOv8n object detections on representative keyframes.')

add_heading2('7.5 Multi-Tier Mapping and Obstacle Component Analysis')
add_p('Connected-component analysis revealed 26 geometric components: 22 body-height components missed by the 2D slice map, and 4 low-level hazards.')
add_img(os.path.join(img_dir, 'fig_slice_vs_3d.png'), 'Figure 7.8: Baseline 2D slice map vs. proposed 3D height-aware occupancy map.')
add_img(os.path.join(img_dir, 'fig_maps_uncertainty.png'), 'Figure 7.9: Height-aware multi-layer spatial maps and uncertainty heatmap.')

add_heading2('7.6 Quantitative Planner Comparison (Fair Benchmark on 6 Identical Routes)')
add_table_data(
    ['Planner Architecture', 'Success', 'Length (m)', 'Hazards', 'Violations', 'Clearance (m)', 'Mean U', 'Time (s)'],
    [
        ['Baseline (2D Slice A*)', '6/6 (100%)', '1.847', '0.0', '8.33', '0.399', '0.303', '0.003'],
        ['Clearance-Aware (0.30 m)', '6/6 (100%)', '1.847', '0.0', '8.33', '0.399', '0.303', '0.003'],
        ['Proposed (3D Risk-Aware)', '6/6 (100%)', '1.868', '0.0', '0.00', '0.442', '0.347', '0.003'],
    ]
)
add_p('Key Planner Insights: (1) All planners solved 6/6 routes; (2) Proposed planner completely eliminated accessibility violations (from 8.33 to 0.00); (3) Proposed planner required only 1.1% path length increase (1.868 m vs. 1.847 m); (4) Minimum obstacle clearance widened by +10.8% (0.442 m vs. 0.399 m); (5) Hazard hits were 0 for all planners (no hazard reduction claimed); (6) Planning latency averaged 0.003 s across all architectures.')
add_img(os.path.join(img_dir, 'fig_planner_tests.png'), 'Figure 7.10: Navigation paths generated by the three planners across all six benchmark routes.')
add_img(os.path.join(img_dir, 'fig_planner_comparison.png'), 'Figure 7.11: Summary of planned trajectories and hazard avoidance.')

add_heading2('7.7 Additional Evaluation Metrics')
add_table_data(
    ['Representation', 'Accuracy', 'Precision', 'Recall', 'F1-Score', 'ROC-AUC', 'Evaluation Basis'],
    [
        ['Baseline (2D Slice Map)', '0.379', '1.000', '0.170', '0.291', '0.585', '2D slice mask vs. 3D reference'],
        ['Proposed (3D Risk Cost)', '--', '--', '--', '--', '0.904', 'Continuous risk cost vs. 3D reference'],
    ]
)
add_p('The baseline 2D slice recalled only 17.0% of true 3D obstacle cells (missing 83.0%), while the proposed continuous risk cost achieved an ROC-AUC of 0.904 against the 3D reference mask. Map uncertainty achieved an ROC-AUC of 0.682 against floor height anomalies.')

# ================= CHAPTER 8 =================
add_heading1('CHAPTER 8: CONCLUSION AND FUTURE SCOPE')
add_p('This project demonstrated that height-aware spatial mapping and accessibility modeling significantly enhance assistive navigation safety, eliminating narrow corridor entrapments with only a 1.1% path length increase and 3 ms latency. Future work includes dense loop-closure visual SLAM, volumetric octrees (OctoMap), panoptic segmentation, and physical motorized wheelchair trials.')

# ================= REFERENCES =================
add_heading1('REFERENCES')
refs = [
    '[1] J. Sturm, N. Engelhard, F. Endres, W. Burgard, and D. Cremers, "A benchmark for the evaluation of RGB-D SLAM systems," in IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), 2012, pp. 573-580.',
    '[2] P. E. Hart, N. J. Nilsson, and B. Raphael, "A formal basis for the heuristic determination of minimum cost paths," IEEE Transactions on Systems Science and Cybernetics, vol. 4, no. 2, pp. 100-107, 1968.',
    '[3] B. Curless and M. Levoy, "A volumetric method for building complex models from range images," in Proceedings of the 23rd Annual Conference on Computer Graphics and Interactive Techniques (SIGGRAPH), 1996, pp. 303-312.',
    '[4] R. A. Newcombe et al., "KinectFusion: Real-time dense surface mapping and tracking," in 10th IEEE International Symposium on Mixed and Augmented Reality (ISMAR), 2011, pp. 127-136.',
    '[5] R. Mur-Artal, J. M. M. Montiel, and J. D. Tardos, "ORB-SLAM: A versatile and accurate monocular SLAM system," IEEE Transactions on Robotics, vol. 31, no. 5, pp. 1147-1163, 2015.',
    '[6] R. Mur-Artal and J. D. Tardos, "ORB-SLAM2: An open-source SLAM system for monocular, stereo, and RGB-D cameras," IEEE Transactions on Robotics, vol. 33, no. 5, pp. 1255-1262, 2017.',
    '[7] C. Campos et al., "ORB-SLAM3: An accurate open-source library for visual, visual--inertial, and multimap SLAM," IEEE Transactions on Robotics, vol. 37, no. 6, pp. 1874-1890, 2021.',
    '[8] C. Kerl, J. Sturm, and D. Cremers, "Dense visual SLAM for RGB-D cameras," in IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS), 2013, pp. 2100-2106.',
    '[9] A. Hornung et al., "OctoMap: An efficient probabilistic 3D mapping framework based on octrees," Autonomous Robots, vol. 34, no. 3, pp. 189-206, 2013.',
    '[10] A. Elfes, "Using occupancy grids for mobile robot perception and navigation," Computer, vol. 22, no. 6, pp. 46-57, 1989.',
    '[11] H. Moravec and A. Elfes, "High resolution maps from wide angle sonar," in IEEE International Conference on Robotics and Automation (ICRA), 1985, pp. 116-121.',
    '[12] Z. Xie et al., "A Multi-Sensory Guidance System for the Visually Impaired Using YOLO and ORB-SLAM," Information, vol. 13, no. 7, p. 343, 2022.',
    '[13] C. Cong et al., "SEG-SLAM: Dynamic Indoor RGB-D Visual SLAM Integrating Geometric and YOLOv5-Based Semantic Information," Sensors, vol. 24, no. 7, p. 2102, 2024.',
    '[14] R. B. Rusu and S. Cousins, "3D is here: Point Cloud Library (PCL)," in IEEE International Conference on Robotics and Automation (ICRA), 2011, pp. 1-4.',
    '[15] Q.-Y. Zhou, J. Park, and V. Koltun, "Open3D: A modern library for 3D data processing," arXiv preprint arXiv:1801.09847, 2018.',
    '[16] G. Jocher, A. Chaurasia, and J. Qiu, "Ultralytics YOLOv8," 2023. [Online]. Available: https://github.com/ultralytics/ultralytics',
    '[17] J. Redmon, S. Divvala, R. Girshick, and A. Farhadi, "You only look once: Unified, real-time object detection," in IEEE Conference on Computer Vision and Pattern Recognition (CVPR), 2016, pp. 779-788.',
    '[18] Department of Justice, "2010 ADA Standards for Accessible Design," U.S. Department of Justice, Tech. Rep., 2010.',
    '[19] F. Steinbr{\"u}cker, J. Sturm, and D. Cremers, "Real-time visual odometry from dense RGB-D images," in ICCV Workshops, 2011, pp. 719-722.'
]
for ref in refs:
    add_p(ref)

out_docx = r'C:\Users\Srinivas\Downloads\CV_Project_Report\CV_Project_Report.docx'
doc.save(out_docx)
print(f'Saved DOCX report to {out_docx} successfully!')
