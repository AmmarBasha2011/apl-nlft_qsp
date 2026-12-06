"""مولّد تلقائياً — مكتبة nlft_qsp لـ APL.

مكتبة nlft_qsp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nlft_qsp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NLFT_QSP_FUNCS = {
    "نلفت_قسب_ابروكسيمات_تشيبيشيف_ابروكسيمات": "nlft_qsp.approximate.chebyshev_approximate",
    "نلفت_قسب_ابروكسيمات_فاورير_ابروكسيمات": "nlft_qsp.approximate.fourier_approximate",
    "نلفت_قسب_ابروكسيمات_لاورينت_ابروكسيماتيون": "nlft_qsp.approximate.laurent_approximation",
    "نلفت_قسب_بلوت_بلوت_تشيبيشيف": "nlft_qsp.plot.plot_chebyshev",
    "نلفت_قسب_بلوت_بلوت_سوبورت_2_د": "nlft_qsp.plot.plot_support_2d",
    "نلفت_قسب_بلوت_بلوت_فاورير": "nlft_qsp.plot.plot_fourier",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون": "nlft_qsp.poly.ChebyshevTExpansion",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_إلى_كثير_حدود": "nlft_qsp.poly.ChebyshevTExpansion.to_polynomial",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_إلى_لاورينت": "nlft_qsp.poly.ChebyshevTExpansion.to_laurent",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_حمّل_جسون": "nlft_qsp.poly.ChebyshevTExpansion.load_json",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_ديجري": "nlft_qsp.poly.ChebyshevTExpansion.degree",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_فروم_كثير_حدود": "nlft_qsp.poly.ChebyshevTExpansion.from_polynomial",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_فروم_لاورينت_كثير_حدود": "nlft_qsp.poly.ChebyshevTExpansion.from_laurent_polynomial",
    "نلفت_قسب_بولي_تشيبيشيف_T_يكسبانسيون_فرّغ_جسون": "nlft_qsp.poly.ChebyshevTExpansion.dump_json",
    "نلفت_قسب_بولي_كثير_حدود": "nlft_qsp.poly.Polynomial",
    "نلفت_قسب_بولي_كثير_حدود_اناليتيك_جزء": "nlft_qsp.poly.Polynomial.analytic_part",
    "نلفت_قسب_بولي_كثير_حدود_انتي_اناليتيك_جزء": "nlft_qsp.poly.Polynomial.anti_analytic_part",
    "نلفت_قسب_بولي_كثير_حدود_بلوك_ماتريكس": "nlft_qsp.poly.Polynomial.block_matrix",
    "نلفت_قسب_بولي_كثير_حدود_ترونكات": "nlft_qsp.poly.Polynomial.truncate",
    "نلفت_قسب_بولي_كثير_حدود_حمّل_جسون": "nlft_qsp.poly.Polynomial.load_json",
    "نلفت_قسب_بولي_كثير_حدود_دوبليكات": "nlft_qsp.poly.Polynomial.duplicate",
    "نلفت_قسب_بولي_كثير_حدود_دياجونال_بلوك_ماتريكس": "nlft_qsp.poly.Polynomial.diagonal_block_matrix",
    "نلفت_قسب_بولي_كثير_حدود_ستشوارز_ترانسفورم": "nlft_qsp.poly.Polynomial.schwarz_transform",
    "نلفت_قسب_بولي_كثير_حدود_سوب_نورم": "nlft_qsp.poly.Polynomial.sup_norm",
    "نلفت_قسب_بولي_كثير_حدود_شارب": "nlft_qsp.poly.Polynomial.sharp",
    "نلفت_قسب_بولي_كثير_حدود_شيفت": "nlft_qsp.poly.Polynomial.shift",
    "نلفت_قسب_بولي_كثير_حدود_فرّغ_جسون": "nlft_qsp.poly.Polynomial.dump_json",
    "نلفت_قسب_بولي_كثير_حدود_فقط_بوسيتيف_ديجريس": "nlft_qsp.poly.Polynomial.only_positive_degrees",
    "نلفت_قسب_بولي_كثير_حدود_فقط_نيجاتيف_ديجريس": "nlft_qsp.poly.Polynomial.only_negative_degrees",
    "نلفت_قسب_بولي_كثير_حدود_كونجوجات": "nlft_qsp.poly.Polynomial.conjugate",
    "نلفت_قسب_بولي_كثير_حدود_هيلبيرت_ترانسفورم": "nlft_qsp.poly.Polynomial.hilbert_transform",
    "نلفت_قسب_بولي_كثير_حدود_يفال_عند_روتس_من_ونيتي": "nlft_qsp.poly.Polynomial.eval_at_roots_of_unity",
    "نلفت_قسب_بولي_كثير_حدود_يفيكتيف_ديجري": "nlft_qsp.poly.Polynomial.effective_degree",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل": "nlft_qsp.poly.ComplexL0Sequence",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_سوبورت": "nlft_qsp.poly.ComplexL0Sequence.support",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_ل_2_سكواريد_نورم": "nlft_qsp.poly.ComplexL0Sequence.l2_squared_norm",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_ل_2_نورم": "nlft_qsp.poly.ComplexL0Sequence.l2_norm",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_هل_ريل": "nlft_qsp.poly.ComplexL0Sequence.is_real",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_هل_متماثل": "nlft_qsp.poly.ComplexL0Sequence.is_symmetric",
    "نلفت_قسب_بولي_كومبليكس_L_0_تسلسل_هل_يماجيناري": "nlft_qsp.poly.ComplexL0Sequence.is_imaginary",
    "نلفت_قسب_راند_عشوائي_تسلسل": "nlft_qsp.rand.random_sequence",
    "نلفت_قسب_راند_عشوائي_ريل": "nlft_qsp.rand.random_real",
    "نلفت_قسب_راند_عشوائي_ريل_تسلسل": "nlft_qsp.rand.random_real_sequence",
    "نلفت_قسب_راند_عشوائي_ريل_كثير_حدود": "nlft_qsp.rand.random_real_polynomial",
    "نلفت_قسب_راند_عشوائي_قائمة": "nlft_qsp.rand.random_list",
    "نلفت_قسب_راند_عشوائي_كثير_حدود": "nlft_qsp.rand.random_polynomial",
    "نلفت_قسب_راند_عشوائي_كومبليكس": "nlft_qsp.rand.random_complex",
    "نلفت_قسب_سولفيرس_التفاف_وبتيميز_كومبليت": "nlft_qsp.solvers.convolve_optimize.complete",
    "نلفت_قسب_سولفيرس_التفاف_وبتيميز_كومبليكس_التفاف": "nlft_qsp.solvers.convolve_optimize.complex_convolve",
    "نلفت_قسب_سولفيرس_التفاف_وبتيميز_وبجيكتيف_تورتش": "nlft_qsp.solvers.convolve_optimize.objective_torch",
    "نلفت_قسب_سولفيرس_ريمان_هيلبيرت_تويبليتز": "nlft_qsp.solvers.riemann_hilbert.toeplitz",
    "نلفت_قسب_سولفيرس_ريمان_هيلبيرت_سيستيم_ماتريكس": "nlft_qsp.solvers.riemann_hilbert.system_matrix",
    "نلفت_قسب_سولفيرس_ريمان_هيلبيرت_فاكتوريز": "nlft_qsp.solvers.riemann_hilbert.factorize",
    "نلفت_قسب_سولفيرس_ريمان_هيلبيرت_ينلفت": "nlft_qsp.solvers.riemann_hilbert.inlft",
    "نلفت_قسب_سولفيرس_كومبليتيون_بروني_كومبليت": "nlft_qsp.solvers.completion.prony.complete",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_بلوك_بدّل": "nlft_qsp.solvers.completion.janashia_lagvilava.block_transpose",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_بلوك_كونجوجات_بدّل": "nlft_qsp.solvers.completion.janashia_lagvilava.block_conjugate_transpose",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_بلوك_كونجوجات_بدّل_بلوكس": "nlft_qsp.solvers.completion.janashia_lagvilava.block_conjugate_transpose_blocks",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_بلوك_هانكيل": "nlft_qsp.solvers.completion.janashia_lagvilava.block_hankel",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_بوينتويس_تشوليسكي": "nlft_qsp.solvers.completion.janashia_lagvilava.pointwise_cholesky",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_جاناشيا_لاجفيلافا_ونيتاري": "nlft_qsp.solvers.completion.janashia_lagvilava.janashia_lagvilava_unitary",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سبيكترال_عامل": "nlft_qsp.solvers.completion.janashia_lagvilava.spectral_factor",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سطّح_بلوك_هانكيل": "nlft_qsp.solvers.completion.janashia_lagvilava.flatten_block_hankel",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سكالار_سبيكترال_عامل": "nlft_qsp.solvers.completion.janashia_lagvilava.scalar_spectral_factor",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سكالار_سبيكترال_عامل_فروم_يفالس": "nlft_qsp.solvers.completion.janashia_lagvilava.scalar_spectral_factor_from_evals",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سكالار_سبيكترال_فاس": "nlft_qsp.solvers.completion.janashia_lagvilava.scalar_spectral_phase",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_سولف_جل_سيستيم": "nlft_qsp.solvers.completion.janashia_lagvilava.solve_jl_system",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_ماتريكس_ينفيرس_كثير_حدود": "nlft_qsp.solvers.completion.janashia_lagvilava.matrix_inverse_polynomial",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_يد_بلوك_تينسور": "nlft_qsp.solvers.completion.janashia_lagvilava.id_block_tensor",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_يد_بلوك_فيكتور": "nlft_qsp.solvers.completion.janashia_lagvilava.id_block_vector",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_ينفيرس_كثير_حدود": "nlft_qsp.solvers.completion.janashia_lagvilava.inverse_polynomial",
    "نلفت_قسب_سولفيرس_كومبليتيون_ويس_راتيو": "nlft_qsp.solvers.completion.weiss.ratio",
    "نلفت_قسب_سولفيرس_كومبليتيون_ويس_كومبليت": "nlft_qsp.solvers.completion.weiss.complete",
    "نلفت_قسب_سولفيرس_كومبليتيون_ويس_ويس_كونفيرجينك_خطأ": "nlft_qsp.solvers.completion.weiss.WeissConvergenceError",
    "نلفت_قسب_سولفيرس_كومبليتيون_ويس_ويس_ينتيرنال": "nlft_qsp.solvers.completion.weiss.weiss_internal",
    "نلفت_قسب_سولفيرس_لير_ستريبينج_ينلفت": "nlft_qsp.solvers.layer_stripping.inlft",
    "نلفت_قسب_سولفيرس_نلفت_نلفت_ريكورس": "nlft_qsp.solvers.nlfft.nlfft_recurse",
    "نلفت_قسب_سولفيرس_نلفت_ينلفت": "nlft_qsp.solvers.nlfft.inlft",
    "نلفت_قسب_سولفيرس_هالف_تشوليسكي_سولف_سيستيم_ديسبلاسيمينت_ستروكتور": "nlft_qsp.solvers.half_cholesky.solve_system_displacement_structure",
    "نلفت_قسب_سولفيرس_هالف_تشوليسكي_سولف_لدل_سيستيم": "nlft_qsp.solvers.half_cholesky.solve_ldl_system",
    "نلفت_قسب_سولفيرس_هالف_تشوليسكي_هالف_تشوليسكي_لدل": "nlft_qsp.solvers.half_cholesky.half_cholesky_ldl",
    "نلفت_قسب_سولفيرس_هالف_تشوليسكي_هالف_تشوليسكي_ماتريكس_لدل": "nlft_qsp.solvers.half_cholesky.half_cholesky_matrix_ldl",
    "نلفت_قسب_سولفيرس_هالف_تشوليسكي_ينلفت": "nlft_qsp.solvers.half_cholesky.inlft",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس": "nlft_qsp.qsp.GQSPPhaseFactors",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_إلى_كسقسب": "nlft_qsp.qsp.GQSPPhaseFactors.to_xqsp",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_إلى_مو_جقسب": "nlft_qsp.qsp.GQSPPhaseFactors.to_mw_gqsp",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_إلى_نلفس": "nlft_qsp.qsp.GQSPPhaseFactors.to_nlfs",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_إلى_يقسب": "nlft_qsp.qsp.GQSPPhaseFactors.to_yqsp",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_بروسيسينج_وبيراتور": "nlft_qsp.qsp.GQSPPhaseFactors.processing_operator",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_حمّل_جسون": "nlft_qsp.qsp.GQSPPhaseFactors.load_json",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.GQSPPhaseFactors.duplicate",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_ديجري": "nlft_qsp.qsp.GQSPPhaseFactors.degree",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_سولف": "nlft_qsp.qsp.GQSPPhaseFactors.solve",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_سولف_لاورينت": "nlft_qsp.qsp.GQSPPhaseFactors.solve_laurent",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_فاس_وفسيت": "nlft_qsp.qsp.GQSPPhaseFactors.phase_offset",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_فروم_نلفس": "nlft_qsp.qsp.GQSPPhaseFactors.from_nlfs",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_فرّغ_جسون": "nlft_qsp.qsp.GQSPPhaseFactors.dump_json",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_ي_X": "nlft_qsp.qsp.GQSPPhaseFactors.iX",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_ي_Y": "nlft_qsp.qsp.GQSPPhaseFactors.iY",
    "نلفت_قسب_قسب_GQSP_فاس_فاكتورس_ي_Z": "nlft_qsp.qsp.GQSPPhaseFactors.iZ",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس": "nlft_qsp.qsp.QSVTPhaseFactors",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_إلى_تشيبقسب": "nlft_qsp.qsp.QSVTPhaseFactors.to_chebqsp",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_ابروكسيمات": "nlft_qsp.qsp.QSVTPhaseFactors.approximate",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_بروتوكول_كونجوجاتيون": "nlft_qsp.qsp.QSVTPhaseFactors.protocol_conjugation",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_بروسيسينج_وبيراتور_كونجوجاتيون": "nlft_qsp.qsp.QSVTPhaseFactors.processing_operator_conjugation",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_حمّل_جسون": "nlft_qsp.qsp.QSVTPhaseFactors.load_json",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.QSVTPhaseFactors.duplicate",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_سولف": "nlft_qsp.qsp.QSVTPhaseFactors.solve",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_فروم_تشيبقسب": "nlft_qsp.qsp.QSVTPhaseFactors.from_chebqsp",
    "نلفت_قسب_قسب_QSVT_فاس_فاكتورس_فرّغ_جسون": "nlft_qsp.qsp.QSVTPhaseFactors.dump_json",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس": "nlft_qsp.qsp.XQSPPhaseFactors",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_إلى_نلفس": "nlft_qsp.qsp.XQSPPhaseFactors.to_nlfs",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_بروسيسينج_وبيراتور": "nlft_qsp.qsp.XQSPPhaseFactors.processing_operator",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_حمّل_جسون": "nlft_qsp.qsp.XQSPPhaseFactors.load_json",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.XQSPPhaseFactors.duplicate",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_ديجري": "nlft_qsp.qsp.XQSPPhaseFactors.degree",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_سولف": "nlft_qsp.qsp.XQSPPhaseFactors.solve",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_سولف_لاورينت": "nlft_qsp.qsp.XQSPPhaseFactors.solve_laurent",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_فروم_نلفس": "nlft_qsp.qsp.XQSPPhaseFactors.from_nlfs",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_فرّغ_جسون": "nlft_qsp.qsp.XQSPPhaseFactors.dump_json",
    "نلفت_قسب_قسب_XQSP_فاس_فاكتورس_ي_X": "nlft_qsp.qsp.XQSPPhaseFactors.iX",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس": "nlft_qsp.qsp.YQSPPhaseFactors",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_إلى_نلفس": "nlft_qsp.qsp.YQSPPhaseFactors.to_nlfs",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_بروسيسينج_وبيراتور": "nlft_qsp.qsp.YQSPPhaseFactors.processing_operator",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_حمّل_جسون": "nlft_qsp.qsp.YQSPPhaseFactors.load_json",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.YQSPPhaseFactors.duplicate",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_ديجري": "nlft_qsp.qsp.YQSPPhaseFactors.degree",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_سولف": "nlft_qsp.qsp.YQSPPhaseFactors.solve",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_سولف_لاورينت": "nlft_qsp.qsp.YQSPPhaseFactors.solve_laurent",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_فروم_نلفس": "nlft_qsp.qsp.YQSPPhaseFactors.from_nlfs",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_فرّغ_جسون": "nlft_qsp.qsp.YQSPPhaseFactors.dump_json",
    "نلفت_قسب_قسب_YQSP_فاس_فاكتورس_ي_Y": "nlft_qsp.qsp.YQSPPhaseFactors.iY",
    "نلفت_قسب_قسب_اناليتيك_إلى_لاورينت": "nlft_qsp.qsp.analytic_to_laurent",
    "نلفت_قسب_قسب_تشيبقسب_ابروكسيمات": "nlft_qsp.qsp.chebqsp_approximate",
    "نلفت_قسب_قسب_تشيبقسب_سولف": "nlft_qsp.qsp.chebqsp_solve",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_ابروكسيمات": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.approximate",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_بروتوكول_كونجوجاتيون": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.protocol_conjugation",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_بروسيسينج_وبيراتور": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.processing_operator",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_بروسيسينج_وبيراتور_كونجوجاتيون": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.processing_operator_conjugation",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_حمّل_جسون": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.load_json",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.duplicate",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_سولف": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.solve",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_فرّغ_جسون": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.dump_json",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_ي_X": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.iX",
    "نلفت_قسب_قسب_تشيبيشيف_QSP_فاس_فاكتورس_ي_Z": "nlft_qsp.qsp.ChebyshevQSPPhaseFactors.iZ",
    "نلفت_قسب_قسب_تشيبيشيف_إلى_لاورينت": "nlft_qsp.qsp.chebyshev_to_laurent",
    "نلفت_قسب_قسب_جقسب_سولف": "nlft_qsp.qsp.gqsp_solve",
    "نلفت_قسب_قسب_جلب_قسب_فاريانت_كلاس": "nlft_qsp.qsp.get_qsp_variant_class",
    "نلفت_قسب_قسب_فاس_بريفاكتور": "nlft_qsp.qsp.phase_prefactor",
    "نلفت_قسب_قسب_فاس_فاكتورس": "nlft_qsp.qsp.PhaseFactors",
    "نلفت_قسب_قسب_فاس_فاكتورس_إلى_نلفس": "nlft_qsp.qsp.PhaseFactors.to_nlfs",
    "نلفت_قسب_قسب_فاس_فاكتورس_بروتوكول_كونجوجاتيون": "nlft_qsp.qsp.PhaseFactors.protocol_conjugation",
    "نلفت_قسب_قسب_فاس_فاكتورس_بروسيسينج_وبيراتور": "nlft_qsp.qsp.PhaseFactors.processing_operator",
    "نلفت_قسب_قسب_فاس_فاكتورس_بروسيسينج_وبيراتور_كونجوجاتيون": "nlft_qsp.qsp.PhaseFactors.processing_operator_conjugation",
    "نلفت_قسب_قسب_فاس_فاكتورس_بولينوميالس": "nlft_qsp.qsp.PhaseFactors.polynomials",
    "نلفت_قسب_قسب_فاس_فاكتورس_بولينوميالس_باوندس": "nlft_qsp.qsp.PhaseFactors.polynomials_bounds",
    "نلفت_قسب_قسب_فاس_فاكتورس_دوبليكات": "nlft_qsp.qsp.PhaseFactors.duplicate",
    "نلفت_قسب_قسب_فاس_فاكتورس_ديجري": "nlft_qsp.qsp.PhaseFactors.degree",
    "نلفت_قسب_قسب_فاس_فاكتورس_سيجنال_وبيراتور": "nlft_qsp.qsp.PhaseFactors.signal_operator",
    "نلفت_قسب_قسب_فاس_فاكتورس_ي_X": "nlft_qsp.qsp.PhaseFactors.iX",
    "نلفت_قسب_قسب_فاس_فاكتورس_ي_Y": "nlft_qsp.qsp.PhaseFactors.iY",
    "نلفت_قسب_قسب_فاس_فاكتورس_ي_Z": "nlft_qsp.qsp.PhaseFactors.iZ",
    "نلفت_قسب_قسب_قسب_فاريانت": "nlft_qsp.qsp.qsp_variant",
    "نلفت_قسب_قسب_قسفت_ابروكسيمات": "nlft_qsp.qsp.qsvt_approximate",
    "نلفت_قسب_قسب_قسفت_سولف": "nlft_qsp.qsp.qsvt_solve",
    "نلفت_قسب_قسب_كسقسب_سولف": "nlft_qsp.qsp.xqsp_solve",
    "نلفت_قسب_قسب_كسقسب_سولف_لاورينت": "nlft_qsp.qsp.xqsp_solve_laurent",
    "نلفت_قسب_قسب_لاورينت_إلى_اناليتيك": "nlft_qsp.qsp.laurent_to_analytic",
    "نلفت_قسب_قسب_هل_ديفينيت_باريتي": "nlft_qsp.qsp.is_definite_parity",
    "نلفت_قسب_قسب_يقسب_سولف": "nlft_qsp.qsp.yqsp_solve",
    "نلفت_قسب_قسب_يقسب_سولف_لاورينت": "nlft_qsp.qsp.yqsp_solve_laurent",
    "نلفت_قسب_ملف_حمّل_أي": "nlft_qsp.file.load_any",
    "نلفت_قسب_ملف_سيرياليزابل": "nlft_qsp.file.serializable",
    "نلفت_قسب_نلفت_نون_لينير_فاورير_تسلسل": "nlft_qsp.nlft.NonLinearFourierSequence",
    "نلفت_قسب_نلفت_نون_لينير_فاورير_تسلسل_ترانسفورم": "nlft_qsp.nlft.NonLinearFourierSequence.transform",
    "نلفت_قسب_نلفت_نون_لينير_فاورير_تسلسل_ترانسفورم_باوندس": "nlft_qsp.nlft.NonLinearFourierSequence.transform_bounds",
    "نلفت_قسب_نوميريكس_ماتشين_ثريشولد": "nlft_qsp.numerics.machine_threshold",
    "نلفت_قسب_نوميريكس_ماتشين_يبس": "nlft_qsp.numerics.machine_eps",
    "نلفت_قسب_وتيل_التالي_بوير_من_تو": "nlft_qsp.util.next_power_of_two",
    "نلفت_قسب_وتيل_ونيتروتس": "nlft_qsp.util.unitroots",
}

NLFT_QSP_CONSTS = {
    "نلفت_قسب_بولي_POLY_FFT_وركيرس": "nlft_qsp.poly.POLY_FFT_WORKERS",
    "نلفت_قسب_بولي_POLY_ديريكت_ضرب_مصفوفات_MAX_LEN": "nlft_qsp.poly.POLY_DIRECT_MATMUL_MAX_LEN",
    "نلفت_قسب_بولي_POLY_ديريكت_كونفولوتيون_MAX_LEN": "nlft_qsp.poly.POLY_DIRECT_CONVOLUTION_MAX_LEN",
    "نلفت_قسب_سولفيرس_التفاف_وبتيميز_CONV_OPT_MAX_محاولات": "nlft_qsp.solvers.convolve_optimize.CONV_OPT_MAX_ATTEMPTS",
    "نلفت_قسب_سولفيرس_كومبليتيون_جاناشيا_لاجفيلافا_WEISS_MAX_محاولات": "nlft_qsp.solvers.completion.janashia_lagvilava.WEISS_MAX_ATTEMPTS",
    "نلفت_قسب_سولفيرس_كومبليتيون_ويس_WEISS_MAX_محاولات": "nlft_qsp.solvers.completion.weiss.WEISS_MAX_ATTEMPTS",
    "نلفت_قسب_ملف_كومبليكس_TYPE_TAG": "nlft_qsp.file.COMPLEX_TYPE_TAG",
    "نلفت_قسب_ملف_نداري_FLOAT_TYPE_TAG": "nlft_qsp.file.NDARRAY_FLOAT_TYPE_TAG",
    "نلفت_قسب_ملف_نداري_كومبليكس_TYPE_TAG": "nlft_qsp.file.NDARRAY_COMPLEX_TYPE_TAG",
}

IMPORT_MODULES = ['nlft_qsp', 'nlft_qsp.approximate', 'nlft_qsp.file', 'nlft_qsp.nlft', 'nlft_qsp.numerics', 'nlft_qsp.plot', 'nlft_qsp.poly', 'nlft_qsp.qsp', 'nlft_qsp.rand', 'nlft_qsp.solvers.completion.janashia_lagvilava', 'nlft_qsp.solvers.completion.prony', 'nlft_qsp.solvers.completion.weiss', 'nlft_qsp.solvers.convolve_optimize', 'nlft_qsp.solvers.half_cholesky', 'nlft_qsp.solvers.layer_stripping', 'nlft_qsp.solvers.nlfft', 'nlft_qsp.solvers.riemann_hilbert', 'nlft_qsp.util']
IMPORT_CHECK = r"(?<![\w.])(?:nlft_qsp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NLFT_QSP_HELP = [
    "# nlft_qsp - مكتبة nlft_qsp للغة APL",
]

_NLFT_QSP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nlft_qsp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NLFT_QSP_CONSTS:
        return NLFT_QSP_CONSTS[word]
    if word in NLFT_QSP_FUNCS:
        return NLFT_QSP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NLFT_QSP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NLFT_QSP_TOKEN.sub(_nlft_qsp_replace, text)
