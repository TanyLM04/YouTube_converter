#!binbash
cd $(dirname $0)
python3 -m venv venv
source venvbinactivate
pip install -r requirements.txt
echo Setup complete! You can now use run.sh