from digitisation import metrics
from digitisation import data_io
import os

if __name__ == '__main__':

    template_file = './data/resources/both_template.png'

    # rater_a_apmr = data_io.get_source_files('../manikin_data/apmr/manual_annotation/DM/masked_annotations', '.png')
    # auto_rater_apmr = []
    # for f in rater_a_apmr:
    #     result = data_io.get_matched_file(f, '../manikin_data/apmr/output/pain_regions')
    #     if os.path.isfile(result):
    #         auto_rater_apmr.append(result)
    #
    # rater_b_apmr = data_io.get_source_files('../manikin_data/apmr/manual_annotation/MC/masked_annotations', '.png')
    # auto_apmr_all = data_io.get_source_files('../manikin_data/apmr/output/pain_regions', '.png')
    rater_a_synthetic = data_io.get_source_files('./data/synthetic/manual_pixel_maps_masked', '.png')
    rater_auto_synthetic_scanned = data_io.get_source_files('./data/synthetic/output_pdf/pain_regions', '.png')
    rater_auto_synthetic_jpg = data_io.get_source_files('./data/synthetic/output_jpgs_200/pain_regions', '.png')

    rater_a_apmr_data = '../manikin_data/apmr/manual_annotation/DM/pain_extents.csv'
    rater_b_apmr_data = '../manikin_data/apmr/manual_annotation/MC/pain_extents.csv'
    rater_auto_apmr_data = '../manikin_data/apmr/datafiles/pain_extents.csv'
    rater_auto_apmr_all_data = '../manikin_data/apmr/datafiles/pain_extents_all.csv'
    rater_a_synthetic_data = './data/synthetic/datafiles/manual_pain_extents.csv'
    rater_auto_synthetic_scanned_data = './data/synthetic/datafiles_pdf/pain_extents.csv'
    rater_auto_synthetic_jpg_data = './data/synthetic/datafiles_jpgs_200/pain_extents.csv'

    rater_a_keele_data = '/mnt/RDS_Keele/scans/PMR/datafiles/rater_a_pain_extents.csv'
    rater_c_keele_data = '/mnt/RDS_Keele/scans/PMR/datafiles/rater_c_pain_extents.csv'
    rater_auto_keele_data = '/mnt/RDS_Keele/scans/PMR/datafiles/auto_pain_extents.csv'
    # metrics.get_pain_extents(rater_a_apmr, template_file, rater_a_apmr_data)
    # metrics.get_pain_extents(auto_rater_apmr, template_file, rater_auto_apmr_data)
    # metrics.get_pain_extents(rater_b_apmr, template_file, rater_b_apmr_data)
    # metrics.get_pain_extents(auto_apmr_all, template_file, rater_auto_apmr_all_data)
    # metrics.get_pain_extents(rater_a_synthetic, template_file, rater_a_synthetic_data)
    # metrics.get_pain_extents(rater_auto_synthetic_scanned, template_file, rater_auto_synthetic_scanned_data)
    # metrics.get_pain_extents(rater_auto_synthetic_jpg, template_file, rater_auto_synthetic_jpg_data)

    region_maps = data_io.get_source_files('data/resources/widespreadpain_sections', '.png')
    metrics.get_body_region_pain_extent('/mnt/RDS_Keele/2nd_rater/keele_body_region_rater_a.csv',
                                        region_maps, 'data/resources/both_template.png', rater_a_keele_data, 'surveyid')
    metrics.get_body_region_pain_extent('/mnt/RDS_Keele/remapped_files/remapped_bl_pain_manikin.csv',
                                        region_maps, 'data/resources/both_template.png', rater_c_keele_data, 'surveyid')
    metrics.get_body_region_pain_extent('/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output_remapped.csv',
                                        region_maps, 'data/resources/both_template.png', rater_auto_keele_data, 'surveyid')
    print('----pixel based----')
    print('APMR')
    print('Compare auto with rater a')
    metrics.compare_pain_extents(rater_auto_apmr_data, rater_a_apmr_data, 'automated', 'A')
    print('Compare auto with rater b')
    metrics.compare_pain_extents(rater_auto_apmr_data, rater_b_apmr_data, 'automated', 'B')
    print('Compare rater b with rater a')
    metrics.compare_pain_extents(rater_b_apmr_data, rater_a_apmr_data, 'B', 'A')

    print('Synthetic ')
    print('Compare auto scanned with rater a')
    metrics.compare_pain_extents(rater_auto_synthetic_scanned_data, rater_a_synthetic_data, 'auto_scan', 'A')
    print('Compare auto photo with rater a')
    metrics.compare_pain_extents(rater_auto_synthetic_jpg_data, rater_a_synthetic_data, 'auto_photo', 'A')
    print('Compare auto scanned with auto jpg')
    metrics.compare_pain_extents(rater_auto_synthetic_scanned_data, rater_auto_synthetic_jpg_data, 'auto_scan', 'auto_photo')

    print('rater a apmr')
    metrics.get_file_summary_stats(rater_a_apmr_data, 'percent')

    print('rater b apmr')
    metrics.get_file_summary_stats(rater_b_apmr_data, 'percent')

    print('auto rater apmr')
    metrics.get_file_summary_stats(rater_auto_apmr_data, 'percent')

    print('auto rater all apmr')
    metrics.get_file_summary_stats(rater_auto_apmr_all_data, 'percent')

    print('rater a synthetic')
    metrics.get_file_summary_stats(rater_a_synthetic_data, 'percent')

    print('auto rater synthetic scanned')
    metrics.get_file_summary_stats(rater_auto_synthetic_scanned_data, 'percent')

    print('auto rater synthetic jpg')
    metrics.get_file_summary_stats(rater_auto_synthetic_jpg_data, 'percent')

    print('----body region based----')
    rater_a_apmr_data = '../manikin_data/apmr/manual_annotation/DM/dm-body-region_pain_extent.csv'

    rater_auto_apmr_data = '../manikin_data/apmr/datafiles/body_region_pain_extent_manual.csv'
    rater_auto_apmr_all_data = '../manikin_data/apmr/datafiles/body_region_pain_extent_all.csv'
    rater_a_synthetic_data = './data/synthetic/manual_annotations_region_extents.csv'
    rater_auto_synthetic_scanned_data = './data/synthetic/datafiles_pdf/body_region_pain_extent.csv'
    rater_auto_synthetic_jpg_data = './data/synthetic/datafiles_jpgs_200/body_region_pain_extent.csv'
    print('APMR')
    print('Compare auto with rater a')
    metrics.compare_pain_extents(rater_auto_apmr_data, rater_a_apmr_data, 'automated', 'A')

    print('Compare auto body region with auto pixels')
    metrics.compare_pain_extents( rater_a_apmr_data, '../manikin_data/apmr/datafiles/pain_extents.csv', 'auto_region', 'auto_pixel')

    print('Compare rater a body region with rater a pixels')
    metrics.compare_pain_extents(rater_a_apmr_data, '../manikin_data/apmr/manual_annotation/DM/pain_extents.csv', 'A_region', 'A_pixel')

    print('Synthetic ')
    print('Compare auto scanned with rater a')
    metrics.compare_pain_extents(rater_auto_synthetic_scanned_data, rater_a_synthetic_data, 'auto_scan', 'A')
    print('Compare auto photo with rater a')
    metrics.compare_pain_extents(rater_auto_synthetic_jpg_data, rater_a_synthetic_data, 'auto_photo', 'A')
    print('Compare auto scanned with auto jpg')
    metrics.compare_pain_extents(rater_auto_synthetic_scanned_data, rater_auto_synthetic_jpg_data, 'auto_scan', 'auto_photo')

    print('rater a apmr')
    metrics.get_file_summary_stats(rater_a_apmr_data, 'percent')

    print('auto rater apmr')
    metrics.get_file_summary_stats(rater_auto_apmr_data, 'percent')

    print('auto rater all apmr')
    metrics.get_file_summary_stats(rater_auto_apmr_all_data, 'percent')

    print('rater a synthetic')
    metrics.get_file_summary_stats(rater_a_synthetic_data, 'percent')

    print('auto rater synthetic scanned')
    metrics.get_file_summary_stats(rater_auto_synthetic_scanned_data, 'percent')

    print('auto rater synthetic jpg')
    metrics.get_file_summary_stats(rater_auto_synthetic_jpg_data, 'percent')

    print('--Keele--')
    print('Compare auto with rater A')
    metrics.compare_pain_extents(rater_auto_keele_data, rater_a_keele_data, 'automated', 'A')

    print('Compare auto with rater C')
    metrics.compare_pain_extents(rater_auto_keele_data, rater_c_keele_data, 'automated', 'C')

    print('Compare rater A with rater C')
    metrics.compare_pain_extents(rater_a_keele_data, rater_c_keele_data, 'automated', 'C')