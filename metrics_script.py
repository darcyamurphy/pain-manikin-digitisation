from digitisation import metrics
from digitisation import data_io

if __name__ == '__main__':
    # can change these to true after running once if you just want to output results
    skip_synthetic_pdfs = False
    skip_synthetic_jpgs_200 = False
    skip_synthetic_vs_synthetic = False
    skip_apmr = False
    skip_apmr_rater_2 = False
    skip_apmr_humans = False
    skip_keele = False


    if not skip_synthetic_pdfs:
        print('Processing synthetic pdf results')
        ## synthetic pdf metrics
        synthetic_pdf_matched_files = data_io.get_matching_files_dict('data/synthetic/manual_pixel_maps_masked',
                                                                      'data/synthetic/output_pdf/pain_regions',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(synthetic_pdf_matched_files,
                                                       'data/synthetic/datafiles_pdf/nsd_tau5.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(synthetic_pdf_matched_files,
                                                 'data/synthetic/datafiles_pdf/jaccard_full.csv', verbose=False, downscale=1)

        # body-region based jaccard index
        metrics.body_region_jaccard_index('data/synthetic/manual_annotation.csv',
                                          'data/synthetic/datafiles_pdf/body_region_annotations.csv',
                                          'data/synthetic/datafiles_pdf/body_region_jaccard.csv', verbose=False)
        # true positive etc counts
        metrics.sensitivity_specificity('data/synthetic/manual_annotation.csv',
                                          'data/synthetic/datafiles_pdf/body_region_annotations.csv',
                                          'data/synthetic/datafiles_pdf/sensitivity_specificity.csv',
                                         index_col = 'filename', verbose=True)

    if not skip_synthetic_jpgs_200:
        print('Processing synthetic photograph results (200 threshold)')
        ## synthetic photograph metrics
        synthetic_jpg_matched_files = data_io.get_matching_files_dict('data/synthetic/manual_pixel_maps_masked',
                                                                      'data/synthetic/output_jpgs_200/pain_regions',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(synthetic_jpg_matched_files,
                                                       'data/synthetic/datafiles_jpgs_200/nsd_tau5.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(synthetic_jpg_matched_files,
                                                 'data/synthetic/datafiles_jpgs_200/jaccard_full.csv', verbose=False, downscale=1)

        # body-region based jaccard index
        metrics.body_region_jaccard_index('data/synthetic/manual_annotation.csv',
                                          'data/synthetic/datafiles_jpgs_200/body_region_annotations.csv',
                                          'data/synthetic/datafiles_jpgs_200/body_region_jaccard.csv', verbose=False)

        # true positive etc counts
        metrics.sensitivity_specificity('data/synthetic/manual_annotation.csv',
                                          'data/synthetic/datafiles_jpgs_200/body_region_annotations.csv',
                                          'data/synthetic/datafiles_jpgs_200/sensitivity_specificity.csv',
                                         index_col = 'filename', verbose=True)

    if not skip_synthetic_vs_synthetic:
        print('Processing synthetic vs synthetic results')
        ## synthetic photograph metrics
        synthetic_synthetic_matched_files = data_io.get_matching_files_dict('data/synthetic/output_pdf/pain_regions',
                                                                      'data/synthetic/output_jpgs_200/pain_regions',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(synthetic_synthetic_matched_files,
                                                       'data/synthetic/datafiles_synthetic_vs_synthetic/nsd_tau5.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(synthetic_synthetic_matched_files,
                                                 'data/synthetic/datafiles_synthetic_vs_synthetic/jaccard_full.csv', verbose=False, downscale=1)

        # body-region based jaccard index
        metrics.body_region_jaccard_index('data/synthetic/datafiles_pdf/body_region_annotations.csv',
                                          'data/synthetic/datafiles_jpgs_200/body_region_annotations.csv',
                                          'data/synthetic/datafiles_synthetic_vs_synthetic/body_region_jaccard.csv', verbose=False)

        # true positive etc counts
        metrics.sensitivity_specificity('data/synthetic/datafiles_pdf/body_region_annotations.csv',
                                          'data/synthetic/datafiles_jpgs_200/body_region_annotations.csv',
                                          'data/synthetic/datafiles_synthetic_vs_synthetic/sensitivity_specificity.csv',
                                         index_col = 'filename', verbose=True)


    if not skip_apmr:
        print('Processing apmr results (rater 1)')
        ## apmr metrics
        apmr_matched_files = data_io.get_matching_files_dict('../manikin_data/apmr/manual_annotation/DM/masked_annotations',
                                                                      '../manikin_data/apmr/output/pain_regions',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(apmr_matched_files,
                                                       '../manikin_data/apmr/datafiles/nsd_tau5.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(apmr_matched_files,
                                                 '../manikin_data/apmr/datafiles/jaccard_full.csv', verbose=False, downscale=1)
        # body-region based jaccard index
        metrics.body_region_jaccard_index('../manikin_data/apmr/manual_annotation/DM/dm-body-regions.csv',
                                          '../manikin_data/apmr/datafiles/body_region_annotations.csv',
                                          '../manikin_data/apmr/datafiles/body_region_jaccard.csv', verbose=False)

            # true positive etc counts
        metrics.sensitivity_specificity('../manikin_data/apmr/manual_annotation/DM/dm-body-regions.csv',
                                              '../manikin_data/apmr/datafiles/body_region_annotations.csv',
                                              '../manikin_data/apmr/datafiles/sensitivity_specificity.csv',
                                             index_col = 'filename', verbose=True)

    if not skip_apmr_rater_2:
        print('Processing apmr results (rater 2)')
        ## apmr metrics
        apmr_matched_files = data_io.get_matching_files_dict('../manikin_data/apmr/manual_annotation/MC/masked_annotations',
                                                                      '../manikin_data/apmr/output/pain_regions',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(apmr_matched_files,
                                                       '../manikin_data/apmr/datafiles/nsd_tau5_rater_2.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(apmr_matched_files,
                                                 '../manikin_data/apmr/datafiles/jaccard_rater_2_full.csv', verbose=False, downscale=1)

    if not skip_apmr_humans:
        print('Processing apmr human results')
        ## apmr metrics
        apmr_matched_files = data_io.get_matching_files_dict('../manikin_data/apmr/manual_annotation/DM/masked_annotations',
                                                                      '../manikin_data/apmr/manual_annotation/MC/masked_annotations',
                                                                      '.png')

        # normalised surface distance
        metrics.calculate_normalised_surface_distances(apmr_matched_files,
                                                       '../manikin_data/apmr/manual_annotation/datafiles/nsd_tau5.csv',
                                                       5, verbose=False)

        # overall pixel-wise jaccard index
        metrics.calculate_jaccard_indexes_lowmem(apmr_matched_files,
                                                 '../manikin_data/apmr/manual_annotation/datafiles/jaccard_full.csv', verbose=False, downscale=1)

    if not skip_keele:
        # body-region based jaccard index
        metrics.body_region_jaccard_index('/mnt/RDS_Keele/remapped_files/remapped_bl_pain_manikin.csv',
                                          '/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output_remapped.csv',
                                          '/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_c_auto.csv',
                                          index_col = 'surveyid', verbose=True)
        # true positive etc counts
        metrics.sensitivity_specificity('/mnt/RDS_Keele/remapped_files/remapped_bl_pain_manikin.csv',
                                        '/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output_remapped.csv',
                                              '/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_auto.csv',
                                             index_col = 'surveyid', verbose=True)

        # body-region based jaccard index
        metrics.body_region_jaccard_index('/mnt/RDS_Keele/remapped_files/remapped_bl_pain_manikin.csv',
                                          '/mnt/RDS_Keele/2nd_rater/keele_body_region_rater_a.csv',
                                          '/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_c_rater_a.csv',
                                          index_col = 'surveyid', verbose=True)
        # true positive etc counts
        metrics.sensitivity_specificity('/mnt/RDS_Keele/remapped_files/remapped_bl_pain_manikin.csv',
                                        '/mnt/RDS_Keele/2nd_rater/keele_body_region_rater_a.csv',
                                              '/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_rater_a.csv',
                                             index_col = 'surveyid', verbose=True)

        # body-region based jaccard index
        metrics.body_region_jaccard_index(  '/mnt/RDS_Keele/2nd_rater/keele_body_region_rater_a.csv',
                                            '/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output_remapped.csv',
                                          '/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_a_auto.csv',
                                          index_col = 'surveyid', verbose=True)
        # true positive etc counts
        metrics.sensitivity_specificity('/mnt/RDS_Keele/2nd_rater/keele_body_region_rater_a.csv',
                                            '/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output_remapped.csv',
                                              '/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_a_auto.csv',
                                             index_col = 'surveyid', verbose=True)

    print('--Synthetic pdf results--')
    print('Alignment:')
    metrics.get_alignment_stats(['data/synthetic/datafiles_pdf/alignment_log.csv'])
    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('data/synthetic/datafiles_pdf/nsd_tau5.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_pdf/jaccard_full.csv', 'jaccard')
    print('Body-region-based Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_pdf/body_region_jaccard.csv', 'jaccard')
    print('True positive rate (sensitivity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_pdf/sensitivity_specificity.csv', 'sensitivity')
    print('True negative rate (specificity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_pdf/sensitivity_specificity.csv', 'specificity')

    print('--Synthetic jpg results --')
    print('Alignment:')
    metrics.get_alignment_stats(['data/synthetic/datafiles_jpgs_200/alignment_log.csv'])
    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('data/synthetic/datafiles_jpgs_200/nsd_tau5.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_jpgs_200/jaccard_full.csv', 'jaccard')
    print('Body-region-based Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_jpgs_200/body_region_jaccard.csv', 'jaccard')
    print('True positive rate (sensitivity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_jpgs_200/sensitivity_specificity.csv', 'sensitivity')
    print('True negative rate (specificity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_jpgs_200/sensitivity_specificity.csv', 'specificity')

    print('--Synthetic jpg results vs synthetic pdf results')
    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/nsd_tau5.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/jaccard_full.csv', 'jaccard')
    print('Pixel-wise Jaccard (10x10 grid)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/jaccard.csv', 'jaccard')
    print('Body-region-based Jaccard')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/body_region_jaccard.csv', 'jaccard')
    print('True positive rate (sensitivity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/sensitivity_specificity.csv', 'sensitivity')
    print('True negative rate (specificity)')
    metrics.get_file_summary_stats('data/synthetic/datafiles_synthetic_vs_synthetic/sensitivity_specificity.csv', 'specificity')


    print('--APMR results (rater 1)--')
    print('Alignment:')
    metrics.get_alignment_stats(['../manikin_data/apmr/datafiles/alignment_log.csv'])
    print('Pain extent')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/extent_log_auto.csv', 'percent')

    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/nsd_tau5.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/jaccard_full.csv', 'jaccard')
    print('Body-region-based Jaccard')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/body_region_jaccard.csv', 'jaccard')
    print('True positive rate (sensitivity)')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/sensitivity_specificity.csv', 'sensitivity')
    print('True negative rate (specificity)')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/sensitivity_specificity.csv', 'specificity')


    print('--APMR results (rater 2)--')
    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/nsd_tau5_rater_2.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('../manikin_data/apmr/datafiles/jaccard_rater_2_full.csv', 'jaccard')
    print('--human APMR results--')
    print('Normalised Surface Distance')
    metrics.get_file_summary_stats('../manikin_data/apmr/manual_annotation/datafiles/nsd_tau5.csv', 'nsd')
    print('Pixel-wise Jaccard')
    metrics.get_file_summary_stats('../manikin_data/apmr/manual_annotation/datafiles/jaccard_full.csv', 'jaccard')

    # print('-- Keele results --')
    # print('Alignment:')
    # metrics.get_alignment_stats(['/mnt/RDS_Keele/scans/PMR/datafiles/baseline_output/alignment_log.csv'])
    # print('-Rater C vs auto -')
    # print('Body-region-based Jaccard')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_c_auto.csv', 'jaccard')
    # print('True positive rate (sensitivity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_auto.csv', 'sensitivity')
    # print('True negative rate (specificity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_auto.csv', 'specificity')
    #
    # print('-Rater C vs rater a -')
    # print('Body-region-based Jaccard')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_c_rater_a.csv', 'jaccard')
    # print('True positive rate (sensitivity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_rater_a.csv', 'sensitivity')
    # print('True negative rate (specificity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_c_rater_a.csv', 'specificity')
    #
    # print('- Rater a vs auto - ')
    # print('Body-region-based Jaccard')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/body_region_jaccard_rater_a_auto.csv', 'jaccard')
    # print('True positive rate (sensitivity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_a_auto.csv', 'sensitivity')
    # print('True negative rate (specificity)')
    # metrics.get_file_summary_stats('/mnt/RDS_Keele/scans/PMR/datafiles/sensitivity_specificity_rater_a_auto.csv', 'specificity')
