import java.nio.file.Files;
import java.nio.file.Path;
import org.jsoup.Jsoup;

class Probe {
    public static void main(String[] args) throws Exception {
        var doc = Jsoup.parse(Files.readString(Path.of("sample.txt")));
        System.out.printf("jsoup %d %d %d %s%n", doc.select("table > div").size(),
            doc.select("table > tbody").size(), doc.select("p i").size(),
            doc.selectFirst("td").text());
    }
}
