# Goal-Assist-Predictor
Using 5 big league dataset, goal and assist value will be predicted.

Kullanılan Teknolojiler:
sklearn, pandas, numpy, seaborn, XGBoost, FastApi, Uvicorn, Jinja, Gemini

5 büyük lig datasından aldığım dataları önce verileri hazırlayıp daha sonra encoding ve scaling işlemlerinin ardından GridSearchCV ile XGBoost algoritmasından geçirdim. Elde ettiğim modeli Pickle ile kaydedip pyCharma aktardım. FastApi ile modeli alıp predictionu Uvicorn ile ürüne dönüştürdüm. Backend elle, Frontend ise Gemini ile yapıldı. Açmak için terminalden
" py -m uvicorn app:app --reload" komutunu girin.
